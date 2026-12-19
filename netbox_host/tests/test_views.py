# SPDX-License-Identifier: AGPL-3.0-or-later
"""UI view tests (list, add, detail, edit, delete) against real DB rows (no mocks)."""

from __future__ import annotations

from importlib import import_module
from typing import Any

from netbox_services.orm import manager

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

_django_test: Any = import_module("django.test")
_django_urls: Any = import_module("django.urls")
_TestCase: Any = _django_test.TestCase
_reverse: Any = _django_urls.reverse


class HostViewsTest(_TestCase):
    user: Any
    objects: dict[str, Any]

    @classmethod
    def setUpTestData(cls) -> None:
        users_mod: Any = import_module("users.models")
        cls.user = users_mod.User.objects.create_superuser("host-viewer", "viewer@example.com", "pass")
        utils: Any = import_module("netbox_host.tests.utils")
        vm = utils.make_vm("view-vm")
        group = manager(HostGroup).create(virtual_machine=vm, name="media")
        account = manager(HostUser).create(virtual_machine=vm, name="samba", primary_group=group)
        account.groups.add(group)
        managed = manager(HostFile).create(virtual_machine=vm, path="/etc/samba/smb.conf", format="ini")
        cls.objects = {
            "hostgroup": group,
            "hostuser": account,
            "hostdirectory": manager(HostDirectory).create(virtual_machine=vm, path="/srv/samba"),
            "hostsymlink": manager(HostSymlink).create(virtual_machine=vm, path="/srv/link", target="samba"),
            "hostfile": managed,
            "hostfileentry": manager(HostFileEntry).create(file=managed, position=1, key="workgroup", value="EXAMPLE"),
            "hostsystemdunit": manager(HostSystemdUnit).create(virtual_machine=vm, name="smbd.service"),
            "hostpackage": manager(HostPackage).create(virtual_machine=vm, name="samba"),
            "hostsourcecheckout": manager(HostSourceCheckout).create(
                virtual_machine=vm, name="tool", repository="example/plugin"
            ),
        }

    def test_detail_shows_related_groups_and_choice_labels(self) -> None:
        resp = self.client.get(self.objects["hostuser"].get_absolute_url())
        self.assertContains(resp, "media")
        managed = self.objects["hostfile"]
        resp = self.client.get(managed.get_absolute_url())
        self.assertContains(resp, managed.get_format_display())

    def setUp(self) -> None:
        self.client.force_login(self.user)

    def test_all_crud_views_render(self) -> None:
        for name, obj in self.objects.items():
            for route, kwargs in (
                (f"plugins:netbox_host:{name}_list", {}),
                (f"plugins:netbox_host:{name}_add", {}),
                (f"plugins:netbox_host:{name}", {"pk": obj.pk}),
                (f"plugins:netbox_host:{name}_edit", {"pk": obj.pk}),
                (f"plugins:netbox_host:{name}_delete", {"pk": obj.pk}),
            ):
                with self.subTest(route=route):
                    resp = self.client.get(_reverse(route, kwargs=kwargs))
                    expected = (200, 302) if route.endswith("_delete") else (200,)
                    self.assertIn(resp.status_code, expected)
