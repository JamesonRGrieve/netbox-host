# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model invariants against the real test database (no mocks): one host per row, per-host
uniqueness, and the cross-field rules enforced in clean()."""

from typing import Any

from dcim.models import Device
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase
from netbox_services.orm import manager
from virtualization.models import VirtualMachine

from netbox_host.choices import FileFormatChoices, PackageManagerChoices
from netbox_host.models import (
    HostDirectory,
    HostFile,
    HostFileEntry,
    HostGroup,
    HostPackage,
    HostSourceCheckout,
    HostSymlink,
    HostSystemdUnit,
    HostUser,
)

from .utils import make_device, make_vm


class HostScopeTest(TestCase):
    vm: VirtualMachine
    other_vm: VirtualMachine
    device: Device

    @classmethod
    def setUpTestData(cls) -> None:
        cls.vm = make_vm("prod-samba")
        cls.other_vm = make_vm("prod-other")
        cls.device = make_device("backup")

    def test_exactly_one_host_is_enforced_by_the_database(self) -> None:
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostDirectory).create(path="/srv/a")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostDirectory).create(path="/srv/a", device=self.device, virtual_machine=self.vm)

    def test_clean_rejects_no_host_and_two_hosts(self) -> None:
        with self.assertRaises(ValidationError):
            HostDirectory(path="/srv/a").full_clean()
        with self.assertRaises(ValidationError):
            HostDirectory(path="/srv/a", device=self.device, virtual_machine=self.vm).full_clean()

    def test_path_is_unique_per_host_not_globally(self) -> None:
        manager(HostDirectory).create(virtual_machine=self.vm, path="/srv/samba")
        manager(HostDirectory).create(virtual_machine=self.other_vm, path="/srv/samba")
        manager(HostDirectory).create(device=self.device, path="/srv/samba")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostDirectory).create(virtual_machine=self.vm, path="/srv/samba")

    def test_host_property_returns_the_scoped_object(self) -> None:
        on_vm = manager(HostSymlink).create(virtual_machine=self.vm, path="/a", target="b")
        on_device = manager(HostSymlink).create(device=self.device, path="/a", target="b")
        self.assertEqual(on_vm.host, self.vm)
        self.assertEqual(on_device.host, self.device)

    def test_validators_reject_relative_paths_and_bad_modes(self) -> None:
        with self.assertRaises(ValidationError):
            HostDirectory(virtual_machine=self.vm, path="srv/samba").full_clean()
        with self.assertRaises(ValidationError):
            HostDirectory(virtual_machine=self.vm, path="/srv/samba", mode="0899").full_clean()
        HostDirectory(virtual_machine=self.vm, path="/srv/samba", mode="2775").full_clean()

    def test_deleting_the_host_cascades(self) -> None:
        vm = make_vm("doomed")
        manager(HostPackage).create(virtual_machine=vm, name="samba")
        vm.delete()
        self.assertFalse(manager(HostPackage).filter(name="samba").exists())


class HostUserTest(TestCase):
    vm: VirtualMachine
    other_vm: VirtualMachine

    @classmethod
    def setUpTestData(cls) -> None:
        cls.vm = make_vm("prod-samba")
        cls.other_vm = make_vm("prod-other")

    def test_user_with_groups_round_trips(self) -> None:
        primary = manager(HostGroup).create(virtual_machine=self.vm, name="samba", gid=1000)
        media = manager(HostGroup).create(virtual_machine=self.vm, name="media")
        user = manager(HostUser).create(virtual_machine=self.vm, name="samba", uid=1000, primary_group=primary)
        user.groups.set([media])
        self.assertEqual(list(primary.primary_members.all()), [user])
        self.assertEqual(list(media.members.all()), [user])

    def test_appliance_account_round_trips(self) -> None:
        """N4: an appliance's group carries its privileges; its account is enabled and may have an API key."""
        fw = make_device("acct-fw")
        group = manager(HostGroup).create(
            device=fw, name="readonly", privileges=["page-all", "user-config-readonly"], description="API read tier"
        )
        user = manager(HostUser).create(device=fw, name="readonly", primary_group=group, api_key=True)
        self.assertEqual(manager(HostGroup).get(pk=group.pk).privileges, ["page-all", "user-config-readonly"])
        stored = manager(HostUser).get(pk=user.pk)
        self.assertEqual((stored.enabled, stored.api_key, stored.description), (True, True, ""))

    def test_account_defaults(self) -> None:
        user = manager(HostUser).create(virtual_machine=self.vm, name="plain")
        group = manager(HostGroup).create(virtual_machine=self.vm, name="plain")
        self.assertEqual((user.enabled, user.api_key), (True, False))
        self.assertEqual(group.privileges, [])

    def test_primary_group_must_be_on_the_same_host(self) -> None:
        foreign = manager(HostGroup).create(virtual_machine=self.other_vm, name="samba")
        with self.assertRaises(ValidationError):
            HostUser(virtual_machine=self.vm, name="samba", primary_group=foreign).full_clean()

    def test_a_group_in_use_as_primary_cannot_be_deleted(self) -> None:
        primary = manager(HostGroup).create(virtual_machine=self.vm, name="vr")
        manager(HostUser).create(virtual_machine=self.vm, name="vr", primary_group=primary)
        with self.assertRaises(ProtectedError), transaction.atomic():
            primary.delete()


class HostFileTest(TestCase):
    vm: VirtualMachine

    @classmethod
    def setUpTestData(cls) -> None:
        cls.vm = make_vm("prod-wp-omg")

    def test_entries_are_ordered_and_keys_may_repeat(self) -> None:
        f = manager(HostFile).create(
            virtual_machine=self.vm, path="/etc/rsyncd-wp-omg.conf", format=FileFormatChoices.INI
        )
        manager(HostFileEntry).create(file=f, position=20, section="wp-omg-docroot", key="exclude", value="cache")
        manager(HostFileEntry).create(
            file=f, position=10, section="wp-omg-docroot", key="exclude", value="wp-config.php"
        )
        self.assertEqual([e.value for e in f.entries.all()], ["wp-config.php", "cache"])

    def test_position_is_unique_within_a_file(self) -> None:
        f = manager(HostFile).create(virtual_machine=self.vm, path="/etc/x.conf", format=FileFormatChoices.ENV)
        manager(HostFileEntry).create(file=f, position=1, key="A", value="1")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostFileEntry).create(file=f, position=1, key="B", value="2")

    def test_key_value_format_needs_a_separator(self) -> None:
        with self.assertRaises(ValidationError):
            HostFile(virtual_machine=self.vm, path="/etc/x.conf", format=FileFormatChoices.KEY_VALUE).full_clean()
        HostFile(
            virtual_machine=self.vm,
            path="/etc/x.conf",
            format=FileFormatChoices.KEY_VALUE,
            separator=" = ",
        ).full_clean()

    def test_a_secret_entry_carries_a_path_never_a_value(self) -> None:
        f = manager(HostFile).create(virtual_machine=self.vm, path="/etc/x.env", format=FileFormatChoices.ENV)
        with self.assertRaises(ValidationError):
            HostFileEntry(
                file=f, position=1, key="DB_PASSWORD", value="hunter2", openbao_path="secret/x#pw"
            ).full_clean()
        bad_plain: Any = HostFileEntry(file=f, position=1, key="DB_PASSWORD", openbao_path="hunter2")
        with self.assertRaises(ValidationError):
            bad_plain.full_clean()
        bad_url: Any = HostFileEntry(file=f, position=1, key="DB_PASSWORD", openbao_path="https://bao.example/x")
        with self.assertRaises(ValidationError):
            bad_url.full_clean()
        HostFileEntry(file=f, position=1, key="DB_PASSWORD", openbao_path="secret/x#pw").full_clean()

    def test_deleting_a_file_deletes_its_entries(self) -> None:
        f = manager(HostFile).create(virtual_machine=self.vm, path="/etc/y.env", format=FileFormatChoices.ENV)
        manager(HostFileEntry).create(file=f, position=1, key="A", value="1")
        f.delete()
        self.assertFalse(manager(HostFileEntry).exists())


class HostSystemdUnitTest(TestCase):
    vm: VirtualMachine

    @classmethod
    def setUpTestData(cls) -> None:
        cls.vm = make_vm("prod-wp-omg")

    def test_unit_definition_must_be_a_systemd_file(self) -> None:
        env = manager(HostFile).create(virtual_machine=self.vm, path="/etc/x.env", format=FileFormatChoices.ENV)
        with self.assertRaises(ValidationError):
            HostSystemdUnit(virtual_machine=self.vm, name="x.service", file=env).full_clean()

    def test_package_shipped_unit_has_no_file(self) -> None:
        HostSystemdUnit(virtual_machine=self.vm, name="smbd.service").full_clean()

    def test_a_unit_protects_its_definition_file(self) -> None:
        f = manager(HostFile).create(
            virtual_machine=self.vm,
            path="/etc/systemd/system/rsyncd.service",
            format=FileFormatChoices.SYSTEMD,
        )
        manager(HostSystemdUnit).create(virtual_machine=self.vm, name="rsyncd.service", file=f)
        with self.assertRaises(ProtectedError), transaction.atomic():
            f.delete()


class HostPackageTest(TestCase):
    def test_name_is_unique_per_manager_per_host(self) -> None:
        vm = make_vm("prod-penguin")
        manager(HostPackage).create(virtual_machine=vm, manager=PackageManagerChoices.APT, name="git")
        manager(HostPackage).create(virtual_machine=vm, manager=PackageManagerChoices.UV, name="git")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostPackage).create(virtual_machine=vm, manager=PackageManagerChoices.APT, name="git")

    def test_group_defaults_empty_and_does_not_widen_uniqueness(self) -> None:
        vm = make_vm("prod-frappe")
        p = manager(HostPackage).create(virtual_machine=vm, name="mariadb-server", group="mariadb")
        self.assertEqual(manager(HostPackage).create(virtual_machine=vm, name="git").group, "")
        self.assertEqual(p.group, "mariadb")
        # A package is on a host once, whatever its group.
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostPackage).create(virtual_machine=vm, name="mariadb-server", group="other")

    def test_freebsd_pkg_manager_on_a_device(self) -> None:
        edge = make_device("edge-fw")
        p = HostPackage(device=edge, manager=PackageManagerChoices.PKG, name="os-haproxy")
        p.full_clean()
        p.save()
        self.assertEqual(manager(HostPackage).get(device=edge, name="os-haproxy").manager, "pkg")
        # The same name under another manager is a different package on the host.
        manager(HostPackage).create(device=edge, manager=PackageManagerChoices.APT, name="os-haproxy")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostPackage).create(device=edge, manager=PackageManagerChoices.PKG, name="os-haproxy")


class HostSourceCheckoutTest(TestCase):
    """Code a host fetches from a public git repository (typed home of opnsense_source_plugins)."""

    def test_round_trips_on_a_device_with_ref_defaulting_to_main(self) -> None:
        fw = make_device("src-fw")
        c: Any = HostSourceCheckout(
            device=fw, name="mcpserver", repository="example/opnsense-mcp", subdirectory="McpServer"
        )
        c.full_clean()
        c.save()
        self.assertEqual(manager(HostSourceCheckout).get(device=fw).ref, "main")
        self.assertEqual(str(c), "src-fw: mcpserver (example/opnsense-mcp@main)")

    def test_name_is_unique_per_host(self) -> None:
        fw = make_device("src-dup")
        manager(HostSourceCheckout).create(device=fw, name="mcpserver", repository="example/a")
        manager(HostSourceCheckout).create(device=make_device("src-other"), name="mcpserver", repository="example/a")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(HostSourceCheckout).create(device=fw, name="mcpserver", repository="example/b")

    def test_repository_and_subdirectory_are_validated(self) -> None:
        fw = make_device("src-bad")
        ok: Any = HostSourceCheckout(device=fw, name="ok", repository="https://git.example.com/a/b.git")
        ok.full_clean()
        cases = (
            {"repository": "not a repo"},
            {"repository": "http://insecure.example.com/a.git"},
            {"repository": "example/a", "subdirectory": "/abs"},
            {"repository": "example/a", "subdirectory": "../escape"},
        )
        for fields in cases:
            with self.subTest(fields=fields), self.assertRaises(ValidationError):
                bad: Any = HostSourceCheckout(device=fw, name="bad", **fields)
                bad.full_clean()
