# SPDX-License-Identifier: AGPL-3.0-or-later
"""Host OS configuration, one row per declared object, scoped to exactly one host.

A *host* is a ``dcim.Device`` (a hypervisor or appliance) or a ``virtualization.VirtualMachine``
(an LXC container or KVM guest). Every model here carries both FKs and a check constraint that
exactly one is set, so the pipeline reads "everything declared on host X" with one filter.

* :class:`HostGroup` / :class:`HostUser` -- OS and appliance accounts (N4: an appliance group's privileges, an
  account's API key; the key's OpenBao path is a netbox-services SecretReference on the user).
* :class:`HostDirectory` / :class:`HostSymlink` -- filesystem layout.
* :class:`HostFile` + :class:`HostFileEntry` -- a managed file and its ordered entries.
* :class:`HostSystemdUnit` -- a unit's desired state; its definition is a :class:`HostFile`.
* :class:`HostPackage` -- an OS or language package.
* :class:`HostSourceCheckout` -- code a host fetches from a public git repository at a ref.

Owners and groups are names, not FKs: many are created by packages (``www-data``), not declared.
"""

from __future__ import annotations

from typing import ClassVar

from django.contrib.postgres.fields import ArrayField
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel
from netbox_services.hostscope import HostScopedModel, host_constraints
from netbox_services.validators import validate_openbao_ref

from .choices import FileFormatChoices, PackageManagerChoices, PackageStateChoices

MODE_VALIDATOR = RegexValidator(r"^[0-7]{3,4}$", "An octal file mode such as 0644 or 755.")
PATH_VALIDATOR = RegexValidator(r"^/", "An absolute path.")
REPOSITORY_VALIDATOR = RegexValidator(
    r"^(https://\S+|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)$", "owner/name on GitHub, or an https:// clone URL."
)
SUBDIRECTORY_VALIDATOR = RegexValidator(r"^(?!/)(?!.*\.\.)\S+$", "A relative path inside the repository.")
NAME_MAX = 64
PATH_MAX = 1024


class HostGroup(HostScopedModel):
    device_id: int | None
    virtual_machine_id: int | None
    name: models.CharField[str] = models.CharField(max_length=NAME_MAX)
    gid: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, help_text="Empty lets the OS allocate one."
    )
    system: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="A system group (groupadd --system)."
    )
    privileges: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=128),
        blank=True,
        default=list,
        help_text="An appliance's privilege ids for the group's members (OPNsense: page-all, user-config-readonly).",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta(HostScopedModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "name")
        verbose_name = "Host Group"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostgroup", "name")

    def __str__(self) -> str:
        return f"{self.host}: {self.name}"


class HostUser(HostScopedModel):
    device_id: int | None
    virtual_machine_id: int | None
    name: models.CharField[str] = models.CharField(max_length=NAME_MAX)
    uid: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, help_text="Empty lets the OS allocate one."
    )
    primary_group: models.ForeignKey[HostGroup | None] = models.ForeignKey(
        HostGroup,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="primary_members",
        help_text="Empty uses the user's own same-named group.",
    )
    groups: models.ManyToManyField[HostGroup, models.Model] = models.ManyToManyField(
        HostGroup, blank=True, related_name="members"
    )
    home: models.CharField[str] = models.CharField(max_length=PATH_MAX, blank=True, validators=[PATH_VALIDATOR])
    shell: models.CharField[str] = models.CharField(max_length=PATH_MAX, blank=True, validators=[PATH_VALIDATOR])
    system: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="A system account (useradd --system)."
    )
    create_home: models.BooleanField[bool] = models.BooleanField(default=False)
    enabled: models.BooleanField[bool] = models.BooleanField(
        default=True, help_text="Off locks the account without removing it."
    )
    api_key: models.BooleanField[bool] = models.BooleanField(
        default=False,
        help_text="The pipeline mints this account one API key and files it at the user's SecretReference "
        "(netbox-services). The key is never stored in NetBox.",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta(HostScopedModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "name")
        verbose_name = "Host User"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostuser", "name")

    def __str__(self) -> str:
        return f"{self.host}: {self.name}"

    def clean(self) -> None:
        super().clean()
        group = self.primary_group
        if group is not None and (group.device_id, group.virtual_machine_id) != (
            self.device_id,
            self.virtual_machine_id,
        ):
            raise ValidationError({"primary_group": "The primary group must be declared on the same host."})


class _OwnedPath(HostScopedModel):
    path: models.CharField[str] = models.CharField(max_length=PATH_MAX, validators=[PATH_VALIDATOR])
    owner: models.CharField[str] = models.CharField(max_length=NAME_MAX, default="root")
    group: models.CharField[str] = models.CharField(max_length=NAME_MAX, default="root")

    class Meta(HostScopedModel.Meta):
        abstract = True

    def __str__(self) -> str:
        return f"{self.host}: {self.path}"


class HostDirectory(_OwnedPath):
    mode: models.CharField[str] = models.CharField(max_length=4, default="0755", validators=[MODE_VALIDATOR])

    class Meta(_OwnedPath.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "path")
        verbose_name = "Host Directory"
        verbose_name_plural = "Host Directories"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostdirectory", "path")


class HostSymlink(_OwnedPath):
    target: models.CharField[str] = models.CharField(
        max_length=PATH_MAX,
        help_text="What the link points at; may be relative to the link's directory.",
    )

    class Meta(_OwnedPath.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "path")
        verbose_name = "Host Symlink"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostsymlink", "path")


class HostFile(_OwnedPath):
    mode: models.CharField[str] = models.CharField(max_length=4, default="0644", validators=[MODE_VALIDATOR])
    format: models.CharField[str] = models.CharField(max_length=16, choices=FileFormatChoices)
    separator: models.CharField[str] = models.CharField(
        max_length=8,
        blank=True,
        help_text="Key/value separator for the key_value format (e.g. ' = ' or ' ').",
    )
    indent: models.CharField[str] = models.CharField(
        max_length=16,
        blank=True,
        help_text="Leading whitespace for key entries inside a section (ini/systemd).",
    )
    header: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="A comment line written at the top."
    )
    description: models.CharField[str] = models.CharField(max_length=255, blank=True)

    class Meta(_OwnedPath.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "path")
        verbose_name = "Host File"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostfile", "path")

    def clean(self) -> None:
        super().clean()
        if self.format == FileFormatChoices.KEY_VALUE and not self.separator:
            raise ValidationError({"separator": "The key_value format needs a separator."})


class HostFileEntry(NetBoxModel):
    """One ordered line of a managed file. ``position`` orders the file; a key may repeat (systemd
    ``ExecStartPre``, rsync ``exclude``), so the unique identity is the position, not the key."""

    file: models.ForeignKey[HostFile] = models.ForeignKey(HostFile, on_delete=models.CASCADE, related_name="entries")
    position: models.PositiveIntegerField[int] = models.PositiveIntegerField()
    section: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="INI/systemd section; empty for flat formats."
    )
    key: models.CharField[str] = models.CharField(max_length=255, blank=True, help_text="Empty for the lines format.")
    value: models.TextField[str] = models.TextField(blank=True)
    openbao_path: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="Secret value: the OpenBao path#key the provider resolves. Never store the secret in value.",
    )

    class Meta(NetBoxModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("file", "position")
        verbose_name = "Host File Entry"
        verbose_name_plural = "Host File Entries"
        constraints: ClassVar[tuple[models.BaseConstraint, ...]] = (
            models.UniqueConstraint(fields=["file", "position"], name="netbox_host_hostfileentry_unique_position"),
        )

    def __str__(self) -> str:
        return f"{self.file.path}#{self.position}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_host:hostfileentry", args=[self.pk])

    def clean(self) -> None:
        super().clean()
        if self.value and self.openbao_path:
            raise ValidationError("A secret entry names its openbao_path and leaves value empty.")
        if self.openbao_path:
            validate_openbao_ref(str(self.openbao_path))


class HostSystemdUnit(HostScopedModel):
    name: models.CharField[str] = models.CharField(
        max_length=255, help_text="The unit name, e.g. rsyncd-wp-omg.service."
    )
    file: models.OneToOneField[HostFile | None] = models.OneToOneField(
        HostFile,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="systemd_unit",
        help_text="The unit definition; empty for a unit a package ships.",
    )
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)
    started: models.BooleanField[bool] = models.BooleanField(default=True)
    restart_on_change: models.BooleanField[bool] = models.BooleanField(default=True)

    class Meta(HostScopedModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "name")
        verbose_name = "Host systemd Unit"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints("netbox_host", "hostsystemdunit", "name")

    def __str__(self) -> str:
        return f"{self.host}: {self.name}"

    def clean(self) -> None:
        super().clean()
        file = self.file
        if file is not None and file.format != FileFormatChoices.SYSTEMD:
            raise ValidationError({"file": "A unit's definition file uses the systemd format."})


class HostPackage(HostScopedModel):
    manager: models.CharField[str] = models.CharField(
        max_length=8, choices=PackageManagerChoices, default=PackageManagerChoices.APT
    )
    name: models.CharField[str] = models.CharField(max_length=255)
    version: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="Empty accepts any version."
    )
    state: models.CharField[str] = models.CharField(
        max_length=8, choices=PackageStateChoices, default=PackageStateChoices.PRESENT
    )
    group: models.CharField[str] = models.CharField(
        max_length=64,
        blank=True,
        help_text=(
            "The install step this package belongs to on its host (e.g. the packages of a repository, "
            "installed after it). Empty is the host's default step. Not a unix group."
        ),
    )

    class Meta(HostScopedModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "manager", "name")
        verbose_name = "Host Package"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints(
            "netbox_host", "hostpackage", "manager", "name"
        )

    def __str__(self) -> str:
        return f"{self.host}: {self.manager}:{self.name}"


class HostSourceCheckout(HostScopedModel):
    """Code a host fetches from a public git repository at ``ref`` and installs from ``subdirectory``, e.g. an
    in-house OPNsense plugin no package repository carries. Typed home of the device custom field
    ``opnsense_source_plugins``; a service the code runs is a native ``ipam.Service`` on the same host."""

    name: models.CharField[str] = models.CharField(
        max_length=NAME_MAX, help_text="The checkout's name on its host (OPNsense: the configd service)."
    )
    repository: models.CharField[str] = models.CharField(max_length=255, validators=[REPOSITORY_VALIDATOR])
    ref: models.CharField[str] = models.CharField(
        max_length=128, default="main", help_text="The branch or tag the host fetches."
    )
    subdirectory: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        validators=[SUBDIRECTORY_VALIDATOR],
        help_text="The part of the repository the install uses (OPNsense: scripts/OPNsense/<subdirectory>).",
    )

    class Meta(HostScopedModel.Meta):
        ordering: ClassVar[tuple[str, ...]] = ("device", "virtual_machine", "name")
        verbose_name = "Host Source Checkout"
        constraints: ClassVar[list[models.BaseConstraint]] = host_constraints(
            "netbox_host", "hostsourcecheckout", "name"
        )

    def __str__(self) -> str:
        return f"{self.host}: {self.name} ({self.repository}@{self.ref})"
