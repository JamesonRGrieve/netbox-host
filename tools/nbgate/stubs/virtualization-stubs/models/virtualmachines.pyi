import logging
from django.db.models import QuerySet
from typing import Any, ClassVar, TypeVar
from collections.abc import Sequence, Iterable, Callable
import datetime, decimal, uuid
import netaddr
from django.db import models
from django.db.models.manager import ManyToManyRelatedManager, RelatedManager
from taggit.managers import _TaggableManager, TaggableManager
from utilities.querysets import RestrictedQuerySet, RestrictedManager, RestrictedRelatedManager, RestrictedManyToManyManager, _RestrictedManagerAccessor, _TreeManagerAccessor
import decimal
from dcim.models import BaseInterface
from dcim.models.mixins import RenderConfigMixin
from extras.models import ConfigContextModel
from netbox.models import NetBoxModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from netbox.models.features import ImageAttachmentsMixin
from netbox.models.mixins import OwnerMixin
from utilities.tracking import TrackingModelMixin
from virtualization.choices import *
import dcim.models
import ipam.models
import tenancy.models
import virtualization.models
import virtualization.models.virtualmachines
import vpn.models
_T = TypeVar('_T')

__all__ = ('VMInterface', 'VirtualDisk', 'VirtualMachine', 'VirtualMachineType')
class VirtualMachineType(ImageAttachmentsMixin, PrimaryModel):
    name: str
    slug: str
    default_platform: dcim.models.Platform | None
    default_platform_id: int | None
    default_vcpus: decimal.Decimal | None
    default_memory: int | None
    virtual_machine_count: int
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    instances: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
class VirtualMachine(ContactsMixin, ImageAttachmentsMixin, RenderConfigMixin, ConfigContextModel, TrackingModelMixin, PrimaryModel):
    virtual_machine_type: virtualization.models.VirtualMachineType | None
    virtual_machine_type_id: int | None
    site: dcim.models.Site | None
    site_id: int | None
    cluster: virtualization.models.Cluster | None
    cluster_id: int | None
    device: dcim.models.Device | None
    device_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    platform: dcim.models.Platform | None
    platform_id: int | None
    name: str
    status: str
    def get_status_display(self) -> str: ...
    start_on_boot: str
    def get_start_on_boot_display(self) -> str: ...
    role: dcim.models.DeviceRole | None
    role_id: int | None
    primary_ip4: ipam.models.IPAddress | None
    primary_ip4_id: int | None
    primary_ip6: ipam.models.IPAddress | None
    primary_ip6_id: int | None
    vcpus: decimal.Decimal | None
    memory: int | None
    disk: int | None
    serial: str
    services: RestrictedRelatedManager[ipam.models.Service]
    interface_count: int
    virtual_disk_count: int
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def apply_type_defaults(self) -> None: ...
    def get_status_color(self) -> Any: ...
    def get_start_on_boot_color(self) -> Any: ...
    @property
    def primary_ip(self) -> Any: ...
    interfaces: RestrictedRelatedManager[virtualization.models.virtualmachines.VMInterface]
class ComponentModel(OwnerMixin, NetBoxModel):
    virtual_machine: virtualization.models.VirtualMachine
    virtual_machine_id: int
    name: str
    description: str
    def __str__(self) -> str: ...
    def to_objectchange(self, action: Any) -> Any: ...
    @property
    def parent_object(self) -> Any: ...
class VMInterface(ComponentModel, BaseInterface, TrackingModelMixin):
    name: str
    _name: str
    virtual_machine: virtualization.models.VirtualMachine
    virtual_machine_id: int
    ip_addresses: RestrictedRelatedManager[ipam.models.IPAddress]
    vrf: ipam.models.VRF | None
    vrf_id: int | None
    fhrp_group_assignments: RestrictedRelatedManager[ipam.models.FHRPGroupAssignment]
    tunnel_terminations: RestrictedRelatedManager[vpn.models.TunnelTermination]
    l2vpn_terminations: RestrictedRelatedManager[vpn.models.L2VPNTermination]
    mac_addresses: RestrictedRelatedManager[dcim.models.MACAddress]
    @property
    def l2vpn_termination(self) -> Any: ...
class VirtualDisk(ComponentModel, TrackingModelMixin):
    size: int
