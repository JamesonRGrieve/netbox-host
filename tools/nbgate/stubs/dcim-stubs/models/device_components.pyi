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
from mptt.models import MPTTModel
from dcim.models.base import PortMappingBase
from dcim.models.mixins import InterfaceValidationMixin
from netbox.models import NetBoxModel
from netbox.models import OrganizationalModel
from netbox.models.mixins import OwnerMixin
from utilities.mptt import TreeManager
from utilities.tracking import TrackingModelMixin
from dcim.choices import *
from dcim.constants import *
from wireless.choices import *
import dcim.models
import dcim.models.device_component_templates
import dcim.models.device_components
import dcim.models.modules
import django.contrib.contenttypes.models
import ipam.models
import vpn.models
import wireless.models
_T = TypeVar('_T')

__all__ = ('BaseInterface', 'CabledObjectModel', 'ConsolePort', 'ConsoleServerPort', 'DeviceBay', 'FrontPort', 'Interface', 'InventoryItem', 'InventoryItemRole', 'ModuleBay', 'PathEndpoint', 'PortMapping', 'PowerOutlet', 'PowerPort', 'RearPort')
class ComponentModel(OwnerMixin, NetBoxModel):
    device: dcim.models.Device
    device_id: int
    name: str
    label: str
    description: str
    _site: dcim.models.Site | None
    _site_id: int | None
    _location: dcim.models.Location | None
    _location_id: int | None
    _rack: dcim.models.Rack | None
    _rack_id: int | None
    def __str__(self) -> str: ...
    def to_objectchange(self, action: Any) -> Any: ...
    @property
    def parent_object(self) -> Any: ...
class ModularComponentModel(ComponentModel):
    module: dcim.models.Module | None
    module_id: int | None
    inventory_items: RestrictedRelatedManager[dcim.models.InventoryItem]
class CabledObjectModel(models.Model):
    cable: dcim.models.Cable | None
    cable_id: int | None
    cable_end: str | None
    def get_cable_end_display(self) -> str: ...
    cable_connector: int | None
    cable_positions: list[int] | None
    mark_connected: bool
    cable_terminations: RestrictedRelatedManager[dcim.models.CableTermination]
    @property
    def link(self) -> Any: ...
    @property
    def link_peers(self) -> Any: ...
    def _get_profile_link_peers(self) -> Any: ...
    @property
    def _occupied(self) -> Any: ...
    @property
    def parent_object(self) -> Any: ...
    @property
    def opposite_cable_end(self) -> Any: ...
    def set_cable_termination(self, termination: Any) -> None: ...
    def clear_cable_termination(self, termination: Any) -> None: ...
class PathEndpoint(models.Model):
    _path: dcim.models.CablePath | None
    _path_id: int | None
    def trace(self) -> Any: ...
    @property
    def path(self) -> Any: ...
    @property
    def connected_endpoints(self) -> Any: ...
class ConsolePort(ModularComponentModel, CabledObjectModel, PathEndpoint, TrackingModelMixin):
    type: str | None
    def get_type_display(self) -> str: ...
    speed: int | None
    def get_speed_display(self) -> str: ...
    clone_fields: tuple[str, ...]
class ConsoleServerPort(ModularComponentModel, CabledObjectModel, PathEndpoint, TrackingModelMixin):
    type: str | None
    def get_type_display(self) -> str: ...
    speed: int | None
    def get_speed_display(self) -> str: ...
    clone_fields: tuple[str, ...]
class PowerPort(ModularComponentModel, CabledObjectModel, PathEndpoint, TrackingModelMixin):
    type: str | None
    def get_type_display(self) -> str: ...
    maximum_draw: int | None
    allocated_draw: int | None
    clone_fields: tuple[str, ...]
    def get_downstream_powerports(self, leg: Any = ...) -> Any: ...
    def get_power_draw(self, _seen: Any = ...) -> Any: ...
    poweroutlets: RestrictedRelatedManager[dcim.models.device_components.PowerOutlet]
class PowerOutlet(ModularComponentModel, CabledObjectModel, PathEndpoint, TrackingModelMixin):
    status: str
    def get_status_display(self) -> str: ...
    type: str | None
    def get_type_display(self) -> str: ...
    power_port: dcim.models.PowerPort | None
    power_port_id: int | None
    feed_leg: str | None
    def get_feed_leg_display(self) -> str: ...
    color: str
    clone_fields: tuple[str, ...]
    def get_status_color(self) -> Any: ...
class BaseInterface(models.Model):
    enabled: bool
    mtu: int | None
    mode: str | None
    def get_mode_display(self) -> str: ...
    parent: BaseInterface | None
    parent_id: int | None
    bridge: BaseInterface | None
    bridge_id: int | None
    untagged_vlan: ipam.models.VLAN | None
    untagged_vlan_id: int | None
    tagged_vlans: RestrictedManyToManyManager[ipam.models.VLAN]
    qinq_svlan: ipam.models.VLAN | None
    qinq_svlan_id: int | None
    vlan_translation_policy: ipam.models.VLANTranslationPolicy | None
    vlan_translation_policy_id: int | None
    primary_mac_address: dcim.models.MACAddress | None
    primary_mac_address_id: int | None
    @property
    def tunnel_termination(self) -> Any: ...
    @property
    def count_ipaddresses(self) -> Any: ...
    @property
    def count_fhrp_groups(self) -> Any: ...
    @property
    def mac_address(self) -> Any: ...
    child_interfaces: RestrictedRelatedManager[dcim.models.device_components.BaseInterface]
    bridge_interfaces: RestrictedRelatedManager[dcim.models.device_components.BaseInterface]
class Interface(InterfaceValidationMixin, ModularComponentModel, BaseInterface, CabledObjectModel, PathEndpoint, TrackingModelMixin):
    _name: str
    vdcs: RestrictedManyToManyManager[dcim.models.VirtualDeviceContext]
    lag: Interface | None
    lag_id: int | None
    type: str
    def get_type_display(self) -> str: ...
    mgmt_only: bool
    speed: int | None
    duplex: str | None
    def get_duplex_display(self) -> str: ...
    wwn: Any
    rf_role: str | None
    def get_rf_role_display(self) -> str: ...
    rf_channel: str | None
    def get_rf_channel_display(self) -> str: ...
    rf_channel_frequency: decimal.Decimal | None
    rf_channel_width: decimal.Decimal | None
    tx_power: int | None
    poe_mode: str | None
    def get_poe_mode_display(self) -> str: ...
    poe_type: str | None
    def get_poe_type_display(self) -> str: ...
    wireless_link: wireless.models.WirelessLink | None
    wireless_link_id: int | None
    wireless_lans: RestrictedManyToManyManager[wireless.models.WirelessLAN]
    vrf: ipam.models.VRF | None
    vrf_id: int | None
    ip_addresses: RestrictedRelatedManager[ipam.models.IPAddress]
    mac_addresses: RestrictedRelatedManager[dcim.models.MACAddress]
    fhrp_group_assignments: RestrictedRelatedManager[ipam.models.FHRPGroupAssignment]
    tunnel_terminations: RestrictedRelatedManager[vpn.models.TunnelTermination]
    l2vpn_terminations: RestrictedRelatedManager[vpn.models.L2VPNTermination]
    clone_fields: tuple[str, ...]
    @property
    def _occupied(self) -> Any: ...
    @property
    def is_wired(self) -> Any: ...
    @property
    def is_virtual(self) -> Any: ...
    @property
    def is_wireless(self) -> Any: ...
    @property
    def is_lag(self) -> Any: ...
    @property
    def is_bridge(self) -> Any: ...
    @property
    def link(self) -> Any: ...
    @property
    def link_peers(self) -> Any: ...
    @property
    def l2vpn_termination(self) -> Any: ...
    @property
    def connected_endpoints(self) -> Any: ...
    member_interfaces: RestrictedRelatedManager[dcim.models.device_components.Interface]
class PortMapping(PortMappingBase):
    device: dcim.models.Device
    device_id: int
    front_port: dcim.models.FrontPort
    front_port_id: int
    rear_port: dcim.models.RearPort
    rear_port_id: int
class FrontPort(ModularComponentModel, CabledObjectModel, TrackingModelMixin):
    type: str
    def get_type_display(self) -> str: ...
    color: str
    positions: int
    clone_fields: tuple[str, ...]
    mappings: RestrictedRelatedManager[dcim.models.device_components.PortMapping]
class RearPort(ModularComponentModel, CabledObjectModel, TrackingModelMixin):
    type: str
    def get_type_display(self) -> str: ...
    color: str
    positions: int
    clone_fields: tuple[str, ...]
    mappings: RestrictedRelatedManager[dcim.models.device_components.PortMapping]
class ModuleBayManager(TreeManager):
    def get_queryset(self, *args: Any, **kwargs: Any) -> Any: ...
class ModuleBay(ModularComponentModel, TrackingModelMixin, MPTTModel):
    parent: ModuleBay | None
    parent_id: int | None
    position: str
    enabled: bool
    _objects_raw: Any
    clone_fields: tuple[str, ...]
    @property
    def _occupied(self) -> Any: ...
    children: RestrictedRelatedManager[dcim.models.device_components.ModuleBay]
    installed_module: dcim.models.modules.Module
class DeviceBay(ComponentModel, TrackingModelMixin):
    installed_device: dcim.models.Device | None
    installed_device_id: int | None
    enabled: bool
    clone_fields: tuple[str, ...]
    @property
    def _occupied(self) -> Any: ...
class InventoryItemRole(OrganizationalModel):
    color: str
    inventory_item_templates: RestrictedRelatedManager[dcim.models.device_component_templates.InventoryItemTemplate]
    inventory_items: RestrictedRelatedManager[dcim.models.device_components.InventoryItem]
class InventoryItem(MPTTModel, ComponentModel, TrackingModelMixin):
    parent: InventoryItem | None
    parent_id: int | None
    component_type: django.contrib.contenttypes.models.ContentType | None
    component_type_id: int | None
    component_id: int | None
    component: Any
    component_id: int
    status: str
    def get_status_display(self) -> str: ...
    role: dcim.models.InventoryItemRole | None
    role_id: int | None
    manufacturer: dcim.models.Manufacturer | None
    manufacturer_id: int | None
    part_id: str
    serial: str
    asset_tag: str | None
    discovered: bool
    clone_fields: tuple[str, ...]
    def get_status_color(self) -> Any: ...
    child_items: RestrictedRelatedManager[dcim.models.device_components.InventoryItem]
