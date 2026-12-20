# SPDX-License-Identifier: AGPL-3.0-or-later
"""Filterset behaviour on real rows: host filters by id and by name, plugin FK filters, plain
field filters and free-text search."""

from typing import Any

from dcim.models import Device
from django.db.models import QuerySet
from django.http import QueryDict
from django.test import TestCase
from netbox.models import NetBoxModel
from netbox_services.orm import manager
from virtualization.models import VirtualMachine

from netbox_host.choices import FileFormatChoices, PackageManagerChoices
from netbox_host.filtersets import FILTERSETS
from netbox_host.models import HostDirectory, HostFile, HostFileEntry, HostGroup, HostPackage, HostUser

from .utils import make_device, make_vm


class FilterSetTest(TestCase):
    vm: VirtualMachine
    device: Device
    file: HostFile
    group: HostGroup

    @classmethod
    def setUpTestData(cls) -> None:
        cls.vm = make_vm("prod-samba")
        cls.device = make_device("backup")
        HostDirectory.objects.create(virtual_machine=cls.vm, path="/srv/samba/nimble", mode="0775")
        HostDirectory.objects.create(virtual_machine=cls.vm, path="/srv/samba/roms")
        HostDirectory.objects.create(device=cls.device, path="/pool_3tb/downloads")
        cls.file = HostFile.objects.create(
            virtual_machine=cls.vm, path="/etc/samba/smb.conf", format=FileFormatChoices.INI
        )
        HostFileEntry.objects.create(file=cls.file, position=1, section="global", key="workgroup", value="ZEPHYREX")
        cls.group = HostGroup.objects.create(virtual_machine=cls.vm, name="media")
        user = HostUser.objects.create(virtual_machine=cls.vm, name="samba")
        user.groups.set([cls.group])
        HostUser.objects.create(virtual_machine=cls.vm, name="vr")
        HostPackage.objects.create(virtual_machine=cls.vm, name="samba")
        HostPackage.objects.create(virtual_machine=cls.vm, name="wsdd2", group="discovery")

    def _qs(self, model: type[NetBoxModel], params: dict[str, Any] | QueryDict) -> QuerySet[Any]:
        return FILTERSETS[model](params, model.objects.all()).qs

    def test_host_filters_by_id_and_name(self) -> None:
        self.assertEqual(self._qs(HostDirectory, {"virtual_machine_id": [self.vm.pk]}).count(), 2)
        self.assertEqual(self._qs(HostDirectory, {"virtual_machine": ["prod-samba"]}).count(), 2)
        self.assertEqual(self._qs(HostDirectory, {"device": ["backup"]}).count(), 1)

    def test_plain_field_filter(self) -> None:
        self.assertEqual(self._qs(HostDirectory, {"mode": ["0775"]}).count(), 1)

    def test_package_group_filter(self) -> None:
        self.assertEqual(self._qs(HostPackage, {"group": ["discovery"]}).count(), 1)
        self.assertEqual(self._qs(HostPackage, {"group": [""]}).count(), 2)  # an empty value is no filter

    def test_package_manager_filter_takes_pkg(self) -> None:
        # manager is a choice field: a single-value ChoiceFilter, fed as a request's query string.
        HostPackage.objects.create(device=self.device, manager=PackageManagerChoices.PKG, name="os-acme-client")
        self.assertEqual(self._qs(HostPackage, QueryDict("manager=pkg")).count(), 1)
        self.assertEqual(self._qs(HostPackage, QueryDict("manager=pkg&device=backup")).count(), 1)
        self.assertEqual(self._qs(HostPackage, QueryDict("manager=apt")).count(), 2)

    def test_search_matches_the_spec_fields(self) -> None:
        self.assertEqual(self._qs(HostDirectory, {"q": "roms"}).count(), 1)
        self.assertEqual(self._qs(HostFileEntry, {"q": "ZEPHYREX"}).count(), 1)

    def test_search_ignores_a_blank_value(self) -> None:
        # The form field strips a blank q before the filter runs, so the method itself is called directly.
        queryset = manager(HostDirectory).all()
        filterset = FILTERSETS[HostDirectory]({}, queryset)
        search = vars(FILTERSETS[HostDirectory])["search"]
        self.assertEqual(search(filterset, queryset, "q", "   ").count(), 3)

    def test_plugin_fk_filters(self) -> None:
        self.assertEqual(self._qs(HostFileEntry, {"file_id": [self.file.pk]}).count(), 1)
        self.assertEqual(self._qs(HostUser, {"groups_id": [self.group.pk]}).count(), 1)
