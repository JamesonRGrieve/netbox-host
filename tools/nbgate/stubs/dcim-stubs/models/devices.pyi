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
from django.contrib.contenttypes.models import ContentType
from extras.models import ConfigContextModel
from netbox.models import NestedGroupModel
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from netbox.models.features import ImageAttachmentsMixin
from netbox.models.mixins import WeightMixin
from utilities.tracking import TrackingModelMixin
from dcim.models.mixins import RenderConfigMixin
from dcim.models.modules import Module
from dcim.choices import *
from dcim.constants import *
from dcim.models.device_components import *
import dcim.models
import dcim.models.cables
import dcim.models.device_component_templates
import dcim.models.device_components
import dcim.models.devices
import dcim.models.modules
import dcim.models.racks
import django.contrib.contenttypes.models
import extras.models
import ipam.models
import tenancy.models
import virtualization.models
import virtualization.models.virtualmachines
_T = TypeVar('_T')

__all__ = ('Device', 'DeviceRole', 'DeviceType', 'MACAddress', 'Manufacturer', 'Platform', 'VirtualChassis', 'VirtualDeviceContext')
class Manufacturer(ContactsMixin, OrganizationalModel):
    inventory_item_templates: RestrictedRelatedManager[dcim.models.device_component_templates.InventoryItemTemplate]
    inventory_items: RestrictedRelatedManager[dcim.models.device_components.InventoryItem]
    device_types: RestrictedRelatedManager[dcim.models.devices.DeviceType]
    platforms: RestrictedRelatedManager[dcim.models.devices.Platform]
    module_types: RestrictedRelatedManager[dcim.models.modules.ModuleType]
    rack_types: RestrictedRelatedManager[dcim.models.racks.RackType]
class DeviceType(ImageAttachmentsMixin, PrimaryModel, WeightMixin):
    manufacturer: dcim.models.Manufacturer
    manufacturer_id: int
    model: str
    slug: str
    default_platform: dcim.models.Platform | None
    default_platform_id: int | None
    part_number: str
    u_height: decimal.Decimal
    exclude_from_utilization: bool
    is_full_depth: bool
    subdevice_role: str | None
    def get_subdevice_role_display(self) -> str: ...
    airflow: str | None
    def get_airflow_display(self) -> str: ...
    front_image: Any
    rear_image: Any
    console_port_template_count: int
    console_server_port_template_count: int
    power_port_template_count: int
    power_outlet_template_count: int
    interface_template_count: int
    front_port_template_count: int
    rear_port_template_count: int
    device_bay_template_count: int
    module_bay_template_count: int
    inventory_item_template_count: int
    device_count: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def full_name(self) -> Any: ...
    def to_yaml(self) -> Any: ...
    @property
    def is_parent_device(self) -> Any: ...
    @property
    def is_child_device(self) -> Any: ...
    port_mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
    instances: RestrictedRelatedManager[dcim.models.devices.Device]
class DeviceRole(NestedGroupModel):
    color: str
    vm_role: bool
    config_template: extras.models.ConfigTemplate | None
    config_template_id: int | None
    clone_fields: tuple[str, ...]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
class Platform(NestedGroupModel):
    manufacturer: dcim.models.Manufacturer | None
    manufacturer_id: int | None
    config_template: extras.models.ConfigTemplate | None
    config_template_id: int | None
    clone_fields: tuple[str, ...]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
class Device(ContactsMixin, ImageAttachmentsMixin, RenderConfigMixin, ConfigContextModel, TrackingModelMixin, PrimaryModel):
    device_type: dcim.models.DeviceType
    device_type_id: int
    role: dcim.models.DeviceRole
    role_id: int
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    platform: dcim.models.Platform | None
    platform_id: int | None
    name: str | None
    serial: str
    asset_tag: str | None
    site: dcim.models.Site
    site_id: int
    location: dcim.models.Location | None
    location_id: int | None
    rack: dcim.models.Rack | None
    rack_id: int | None
    position: decimal.Decimal | None
    face: str | None
    def get_face_display(self) -> str: ...
    status: str
    def get_status_display(self) -> str: ...
    airflow: str | None
    def get_airflow_display(self) -> str: ...
    primary_ip4: ipam.models.IPAddress | None
    primary_ip4_id: int | None
    primary_ip6: ipam.models.IPAddress | None
    primary_ip6_id: int | None
    oob_ip: ipam.models.IPAddress | None
    oob_ip_id: int | None
    cluster: virtualization.models.Cluster | None
    cluster_id: int | None
    virtual_chassis: dcim.models.VirtualChassis | None
    virtual_chassis_id: int | None
    vc_position: int | None
    vc_priority: int | None
    latitude: decimal.Decimal | None
    longitude: decimal.Decimal | None
    services: RestrictedRelatedManager[ipam.models.Service]
    console_port_count: int
    console_server_port_count: int
    power_port_count: int
    power_outlet_count: int
    interface_count: int
    front_port_count: int
    rear_port_count: int
    device_bay_count: int
    module_bay_count: int
    inventory_item_count: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    def _check_duplicate_component_names(self, components: Any) -> None: ...
    def _instantiate_components(self, queryset: Any, bulk_create: Any = ...) -> None: ...
    @property
    def label(self) -> Any: ...
    @property
    def identifier(self) -> Any: ...
    @property
    def primary_ip(self) -> Any: ...
    @property
    def interfaces_count(self) -> Any: ...
    def get_vc_master(self) -> Any: ...
    def vc_interfaces(self, if_master: Any = ...) -> Any: ...
    def get_cables(self, pk_list: Any = ...) -> Any: ...
    def get_children(self) -> Any: ...
    def get_status_color(self) -> Any: ...
    @property
    def total_weight(self) -> Any: ...
    cabletermination_set: RestrictedRelatedManager[dcim.models.cables.CableTermination]
    port_mappings: RestrictedRelatedManager[dcim.models.device_components.PortMapping]
    parent_bay: dcim.models.device_components.DeviceBay
    vc_master_for: dcim.models.devices.VirtualChassis
    vdcs: RestrictedRelatedManager[dcim.models.devices.VirtualDeviceContext]
    modules: RestrictedRelatedManager[dcim.models.modules.Module]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
class VirtualChassis(PrimaryModel):
    master: dcim.models.Device | None
    master_id: int | None
    name: str
    domain: str
    member_count: int
    def __str__(self) -> str: ...
    members: RestrictedRelatedManager[dcim.models.devices.Device]
class VirtualDeviceContext(PrimaryModel):
    device: dcim.models.Device | None
    device_id: int | None
    name: str
    status: str
    def get_status_display(self) -> str: ...
    identifier: int | None
    primary_ip4: ipam.models.IPAddress | None
    primary_ip4_id: int | None
    primary_ip6: ipam.models.IPAddress | None
    primary_ip6_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    comments: str
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    @property
    def primary_ip(self) -> Any: ...
    interfaces: RestrictedRelatedManager[dcim.models.device_components.Interface]
class MACAddress(PrimaryModel):
    mac_address: netaddr.EUI
    assigned_object_type: django.contrib.contenttypes.models.ContentType | None
    assigned_object_type_id: int | None
    assigned_object_id: int | None
    assigned_object: Any
    assigned_object_id: int
    def __str__(self) -> str: ...
    @property
    def is_primary(self) -> Any: ...
