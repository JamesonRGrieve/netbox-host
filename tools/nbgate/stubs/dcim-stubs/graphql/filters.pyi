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
from typing import Annotated
import strawberry
from strawberry.scalars import ID
from strawberry_django import BaseFilterLookup
from strawberry_django import ComparisonFilterLookup
from strawberry_django import FilterLookup
from strawberry_django import StrFilterLookup
from dcim.graphql.filter_mixins import ComponentModelFilterMixin
from dcim.graphql.filter_mixins import ComponentTemplateFilterMixin
from dcim.graphql.filter_mixins import ModularComponentFilterMixin
from dcim.graphql.filter_mixins import ModularComponentTemplateFilterMixin
from dcim.graphql.filter_mixins import RackFilterMixin
from extras.graphql.filter_mixins import ConfigContextFilterMixin
from netbox.graphql.filter_mixins import ImageAttachmentFilterMixin
from netbox.graphql.filter_mixins import WeightFilterMixin
from netbox.graphql.filters import BaseModelFilter
from netbox.graphql.filters import ChangeLoggedModelFilter
from netbox.graphql.filters import NestedGroupModelFilter
from netbox.graphql.filters import NetBoxModelFilter
from netbox.graphql.filters import OrganizationalModelFilter
from netbox.graphql.filters import PrimaryModelFilter
from tenancy.graphql.filter_mixins import ContactFilterMixin
from tenancy.graphql.filter_mixins import TenancyFilterMixin
from dcim.graphql.filter_mixins import CabledObjectModelFilterMixin
from dcim.graphql.filter_mixins import InterfaceBaseFilterMixin
from dcim.graphql.filter_mixins import RenderConfigFilterMixin
from dcim.constants import *
_T = TypeVar('_T')

__all__ = ('CableBundleFilter', 'CableFilter', 'CableTerminationFilter', 'ConsolePortFilter', 'ConsolePortTemplateFilter', 'ConsoleServerPortFilter', 'ConsoleServerPortTemplateFilter', 'DeviceBayFilter', 'DeviceBayTemplateFilter', 'DeviceFilter', 'DeviceRoleFilter', 'DeviceTypeFilter', 'FrontPortFilter', 'FrontPortTemplateFilter', 'InterfaceFilter', 'InterfaceTemplateFilter', 'InventoryItemFilter', 'InventoryItemRoleFilter', 'InventoryItemTemplateFilter', 'LocationFilter', 'MACAddressFilter', 'ManufacturerFilter', 'ModuleBayFilter', 'ModuleBayTemplateFilter', 'ModuleFilter', 'ModuleTypeFilter', 'ModuleTypeProfileFilter', 'PlatformFilter', 'PortMappingFilter', 'PortTemplateMappingFilter', 'PowerFeedFilter', 'PowerOutletFilter', 'PowerOutletTemplateFilter', 'PowerPanelFilter', 'PowerPortFilter', 'PowerPortTemplateFilter', 'RackFilter', 'RackGroupFilter', 'RackReservationFilter', 'RackRoleFilter', 'RackTypeFilter', 'RearPortFilter', 'RearPortTemplateFilter', 'RegionFilter', 'SiteFilter', 'SiteGroupFilter', 'VirtualChassisFilter', 'VirtualDeviceContextFilter')
class CableBundleFilter(PrimaryModelFilter):
    name: StrFilterLookup[str] | None
class CableFilter(TenancyFilterMixin, PrimaryModelFilter):
    type: BaseFilterLookup[Annotated['CableTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    status: BaseFilterLookup[Annotated['LinkStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    label: StrFilterLookup[str] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
    length: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    length_unit: BaseFilterLookup[Annotated['CableLengthUnitEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    terminations: Annotated['CableTerminationFilter', strawberry.lazy('dcim.graphql.filters')] | None
class CableTerminationFilter(ChangeLoggedModelFilter):
    cable: Annotated['CableFilter', strawberry.lazy('dcim.graphql.filters')] | None
    cable_id: ID | None
    cable_end: BaseFilterLookup[Annotated['CableEndEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    termination_type: Annotated['CableTerminationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    termination_id: ID | None
    _device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _rack: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
class ConsolePortFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['ConsolePortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    speed: BaseFilterLookup[Annotated['ConsolePortSpeedEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class ConsolePortTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['ConsolePortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class ConsoleServerPortFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['ConsolePortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    speed: BaseFilterLookup[Annotated['ConsolePortSpeedEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class ConsoleServerPortTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['ConsolePortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class DeviceFilter(ContactFilterMixin, TenancyFilterMixin, ImageAttachmentFilterMixin, RenderConfigFilterMixin, ConfigContextFilterMixin, PrimaryModelFilter):
    device_type: Annotated['DeviceTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_type_id: ID | None
    role: Annotated['DeviceRoleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    role_id: ID | None
    platform: Annotated['PlatformFilter', strawberry.lazy('dcim.graphql.filters')] | None
    name: StrFilterLookup[str] | None
    serial: StrFilterLookup[str] | None
    asset_tag: StrFilterLookup[str] | None
    site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    site_id: ID | None
    location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    location_id: Annotated['TreeNodeFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    rack: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rack_id: ID | None
    position: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    face: BaseFilterLookup[Annotated['DeviceFaceEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    status: BaseFilterLookup[Annotated['DeviceStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    airflow: BaseFilterLookup[Annotated['DeviceAirflowEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    primary_ip4: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip4_id: ID | None
    primary_ip6: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip6_id: ID | None
    oob_ip: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    oob_ip_id: ID | None
    cluster: Annotated['ClusterFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    cluster_id: ID | None
    virtual_chassis: Annotated['VirtualChassisFilter', strawberry.lazy('dcim.graphql.filters')] | None
    virtual_chassis_id: ID | None
    vc_position: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    vc_priority: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    latitude: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    longitude: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    consoleports: Annotated['ConsolePortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    consoleserverports: Annotated['ConsoleServerPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    poweroutlets: Annotated['PowerOutletFilter', strawberry.lazy('dcim.graphql.filters')] | None
    powerports: Annotated['PowerPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    interfaces: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    frontports: Annotated['FrontPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rearports: Annotated['RearPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    devicebays: Annotated['DeviceBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modulebays: Annotated['ModuleBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modules: Annotated['ModuleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    console_port_count: FilterLookup[int] | None
    console_server_port_count: FilterLookup[int] | None
    power_port_count: FilterLookup[int] | None
    power_outlet_count: FilterLookup[int] | None
    interface_count: FilterLookup[int] | None
    front_port_count: FilterLookup[int] | None
    rear_port_count: FilterLookup[int] | None
    device_bay_count: FilterLookup[int] | None
    module_bay_count: FilterLookup[int] | None
    inventory_item_count: FilterLookup[int] | None
class DeviceBayFilter(ComponentModelFilterMixin, NetBoxModelFilter):
    enabled: FilterLookup[bool] | None
    installed_device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    installed_device_id: ID | None
class DeviceBayTemplateFilter(ComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    enabled: FilterLookup[bool] | None
class InventoryItemTemplateFilter(ComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    parent: Annotated['InventoryItemTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    component_type: Annotated['ContentTypeFilter', strawberry.lazy('core.graphql.filters')] | None
    component_id: ID | None
    role: Annotated['InventoryItemRoleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    role_id: ID | None
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    part_id: StrFilterLookup[str] | None
class DeviceRoleFilter(RenderConfigFilterMixin, OrganizationalModelFilter):
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
    vm_role: FilterLookup[bool] | None
class DeviceTypeFilter(ImageAttachmentFilterMixin, WeightFilterMixin, PrimaryModelFilter):
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    model: StrFilterLookup[str] | None
    slug: StrFilterLookup[str] | None
    default_platform: Annotated['PlatformFilter', strawberry.lazy('dcim.graphql.filters')] | None
    default_platform_id: ID | None
    part_number: StrFilterLookup[str] | None
    instances: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    u_height: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    exclude_from_utilization: FilterLookup[bool] | None
    is_full_depth: FilterLookup[bool] | None
    subdevice_role: BaseFilterLookup[Annotated['SubdeviceRoleEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    airflow: BaseFilterLookup[Annotated['DeviceAirflowEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    front_image: Annotated['ImageAttachmentFilter', strawberry.lazy('extras.graphql.filters')] | None
    rear_image: Annotated['ImageAttachmentFilter', strawberry.lazy('extras.graphql.filters')] | None
    consoleporttemplates: Annotated['ConsolePortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    consoleserverporttemplates: Annotated['ConsoleServerPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    powerporttemplates: Annotated['PowerPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    poweroutlettemplates: Annotated['PowerOutletTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    interfacetemplates: Annotated['InterfaceTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    frontporttemplates: Annotated['FrontPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rearporttemplates: Annotated['RearPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    devicebaytemplates: Annotated['DeviceBayTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modulebaytemplates: Annotated['ModuleBayTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    inventoryitemtemplates: Annotated['InventoryItemTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    console_port_template_count: FilterLookup[int] | None
    console_server_port_template_count: FilterLookup[int] | None
    power_port_template_count: FilterLookup[int] | None
    power_outlet_template_count: FilterLookup[int] | None
    interface_template_count: FilterLookup[int] | None
    front_port_template_count: FilterLookup[int] | None
    rear_port_template_count: FilterLookup[int] | None
    device_bay_template_count: FilterLookup[int] | None
    module_bay_template_count: FilterLookup[int] | None
    inventory_item_template_count: FilterLookup[int] | None
    device_count: ComparisonFilterLookup[int] | None
class FrontPortFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['PortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
class FrontPortTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['PortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
class PortMappingFilter(BaseModelFilter):
    device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    front_port: Annotated['FrontPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rear_port: Annotated['RearPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    front_port_position: FilterLookup[int] | None
    rear_port_position: FilterLookup[int] | None
class PortTemplateMappingFilter(BaseModelFilter):
    device_type: Annotated['DeviceTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    module_type: Annotated['ModuleTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    front_port: Annotated['FrontPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rear_port: Annotated['RearPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    front_port_position: FilterLookup[int] | None
    rear_port_position: FilterLookup[int] | None
class MACAddressFilter(PrimaryModelFilter):
    mac_address: StrFilterLookup[str] | None
    assigned_object_type: Annotated['ContentTypeFilter', strawberry.lazy('core.graphql.filters')] | None
    assigned_object_id: ID | None
    def assigned(self, value: Any, prefix: Any) -> Any: ...
    def primary(self, value: Any, prefix: Any) -> Any: ...
class InterfaceFilter(ModularComponentFilterMixin, InterfaceBaseFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    vcdcs: Annotated['VirtualDeviceContextFilter', strawberry.lazy('dcim.graphql.filters')] | None
    lag: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    lag_id: ID | None
    type: BaseFilterLookup[Annotated['InterfaceTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    mgmt_only: FilterLookup[bool] | None
    speed: Annotated['BigIntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    duplex: BaseFilterLookup[Annotated['InterfaceDuplexEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    wwn: StrFilterLookup[str] | None
    parent: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    parent_id: ID | None
    rf_role: BaseFilterLookup[Annotated['WirelessRoleEnum', strawberry.lazy('wireless.graphql.enums')]] | None
    rf_channel: BaseFilterLookup[Annotated['WirelessChannelEnum', strawberry.lazy('wireless.graphql.enums')]] | None
    rf_channel_frequency: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    rf_channel_width: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    tx_power: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    poe_mode: BaseFilterLookup[Annotated['InterfacePoEModeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    poe_type: BaseFilterLookup[Annotated['InterfacePoETypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    wireless_link: Annotated['WirelessLinkFilter', strawberry.lazy('wireless.graphql.filters')] | None
    wireless_link_id: ID | None
    wireless_lans: Annotated['WirelessLANFilter', strawberry.lazy('wireless.graphql.filters')] | None
    vrf: Annotated['VRFFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vrf_id: ID | None
    ip_addresses: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    mac_addresses: Annotated['MACAddressFilter', strawberry.lazy('dcim.graphql.filters')] | None
    fhrp_group_assignments: Annotated['FHRPGroupAssignmentFilter', strawberry.lazy('ipam.graphql.filters')] | None
    tunnel_terminations: Annotated['TunnelTerminationFilter', strawberry.lazy('vpn.graphql.filters')] | None
    l2vpn_terminations: Annotated['L2VPNFilter', strawberry.lazy('vpn.graphql.filters')] | None
    def cabled(self, value: Any, prefix: Any) -> Any: ...
    def connected(self, queryset: Any, value: Any, prefix: Any) -> Any: ...
    def kind(self, queryset: Any, value: Any, prefix: Any) -> Any: ...
class InterfaceTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['InterfaceTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    enabled: FilterLookup[bool] | None
    mgmt_only: FilterLookup[bool] | None
    bridge: Annotated['InterfaceTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    bridge_id: ID | None
    poe_mode: BaseFilterLookup[Annotated['InterfacePoEModeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    poe_type: BaseFilterLookup[Annotated['InterfacePoETypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    rf_role: BaseFilterLookup[Annotated['WirelessRoleEnum', strawberry.lazy('wireless.graphql.enums')]] | None
class InventoryItemFilter(ComponentModelFilterMixin, NetBoxModelFilter):
    parent: Annotated['InventoryItemFilter', strawberry.lazy('dcim.graphql.filters')] | None
    parent_id: ID | None
    component_type: Annotated['ContentTypeFilter', strawberry.lazy('core.graphql.filters')] | None
    component_id: ID | None
    status: BaseFilterLookup[Annotated['InventoryItemStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    role: Annotated['InventoryItemRoleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    role_id: ID | None
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    part_id: StrFilterLookup[str] | None
    serial: StrFilterLookup[str] | None
    asset_tag: StrFilterLookup[str] | None
    discovered: FilterLookup[bool] | None
class InventoryItemRoleFilter(OrganizationalModelFilter):
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
class LocationFilter(ContactFilterMixin, ImageAttachmentFilterMixin, TenancyFilterMixin, NestedGroupModelFilter):
    site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    site_id: ID | None
    status: BaseFilterLookup[Annotated['LocationStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    facility: StrFilterLookup[str] | None
    prefixes: Annotated['PrefixFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class ManufacturerFilter(ContactFilterMixin, OrganizationalModelFilter):
    ...
class ModuleFilter(ConfigContextFilterMixin, PrimaryModelFilter):
    device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_id: ID | None
    module_bay: Annotated['ModuleBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    module_bay_id: ID | None
    module_type: Annotated['ModuleTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    module_type_id: ID | None
    status: BaseFilterLookup[Annotated['ModuleStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    serial: StrFilterLookup[str] | None
    asset_tag: StrFilterLookup[str] | None
    consoleports: Annotated['ConsolePortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    consoleserverports: Annotated['ConsoleServerPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    poweroutlets: Annotated['PowerOutletFilter', strawberry.lazy('dcim.graphql.filters')] | None
    powerports: Annotated['PowerPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    interfaces: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    frontports: Annotated['FrontPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rearports: Annotated['RearPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    devicebays: Annotated['DeviceBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modulebays: Annotated['ModuleBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modules: Annotated['ModuleFilter', strawberry.lazy('dcim.graphql.filters')] | None
class ModuleBayFilter(ModularComponentFilterMixin, NetBoxModelFilter):
    parent: Annotated['ModuleBayFilter', strawberry.lazy('dcim.graphql.filters')] | None
    parent_id: ID | None
    position: StrFilterLookup[str] | None
    enabled: FilterLookup[bool] | None
class ModuleBayTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    position: StrFilterLookup[str] | None
    enabled: FilterLookup[bool] | None
class ModuleTypeProfileFilter(PrimaryModelFilter):
    name: StrFilterLookup[str] | None
class ModuleTypeFilter(ImageAttachmentFilterMixin, WeightFilterMixin, PrimaryModelFilter):
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    profile: Annotated['ModuleTypeProfileFilter', strawberry.lazy('dcim.graphql.filters')] | None
    profile_id: ID | None
    model: StrFilterLookup[str] | None
    part_number: StrFilterLookup[str] | None
    instances: Annotated['ModuleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    airflow: BaseFilterLookup[Annotated['ModuleAirflowEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    consoleporttemplates: Annotated['ConsolePortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    consoleserverporttemplates: Annotated['ConsoleServerPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    powerporttemplates: Annotated['PowerPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    poweroutlettemplates: Annotated['PowerOutletTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    interfacetemplates: Annotated['InterfaceTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    frontporttemplates: Annotated['FrontPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rearporttemplates: Annotated['RearPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    devicebaytemplates: Annotated['DeviceBayTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    modulebaytemplates: Annotated['ModuleBayTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    module_count: ComparisonFilterLookup[int] | None
class PlatformFilter(OrganizationalModelFilter):
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    config_template: Annotated['ConfigTemplateFilter', strawberry.lazy('extras.graphql.filters')] | None
    config_template_id: ID | None
class PowerFeedFilter(CabledObjectModelFilterMixin, TenancyFilterMixin, PrimaryModelFilter):
    power_panel: Annotated['PowerPanelFilter', strawberry.lazy('dcim.graphql.filters')] | None
    power_panel_id: ID | None
    rack: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rack_id: ID | None
    name: StrFilterLookup[str] | None
    status: BaseFilterLookup[Annotated['PowerFeedStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    type: BaseFilterLookup[Annotated['PowerFeedTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    supply: BaseFilterLookup[Annotated['PowerFeedSupplyEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    phase: BaseFilterLookup[Annotated['PowerFeedPhaseEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    voltage: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    amperage: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    max_utilization: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    available_power: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class PowerOutletFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['PowerOutletTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    power_port: Annotated['PowerPortFilter', strawberry.lazy('dcim.graphql.filters')] | None
    power_port_id: ID | None
    feed_leg: BaseFilterLookup[Annotated['PowerOutletFeedLegEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
    status: BaseFilterLookup[Annotated['PowerOutletStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class PowerOutletTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['PowerOutletTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    power_port: Annotated['PowerPortTemplateFilter', strawberry.lazy('dcim.graphql.filters')] | None
    power_port_id: ID | None
    feed_leg: BaseFilterLookup[Annotated['PowerOutletFeedLegEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class PowerPanelFilter(ContactFilterMixin, ImageAttachmentFilterMixin, PrimaryModelFilter):
    site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    site_id: ID | None
    location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    location_id: Annotated['TreeNodeFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    name: StrFilterLookup[str] | None
class PowerPortFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['PowerPortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    maximum_draw: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    allocated_draw: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class PowerPortTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['PowerPortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    maximum_draw: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    allocated_draw: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class RackTypeFilter(ImageAttachmentFilterMixin, RackFilterMixin, WeightFilterMixin, PrimaryModelFilter):
    form_factor: BaseFilterLookup[Annotated['RackFormFactorEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    manufacturer: Annotated['ManufacturerFilter', strawberry.lazy('dcim.graphql.filters')] | None
    manufacturer_id: ID | None
    model: StrFilterLookup[str] | None
    slug: StrFilterLookup[str] | None
    racks: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rack_count: ComparisonFilterLookup[int] | None
class RackFilter(ContactFilterMixin, ImageAttachmentFilterMixin, TenancyFilterMixin, WeightFilterMixin, RackFilterMixin, PrimaryModelFilter):
    form_factor: BaseFilterLookup[Annotated['RackFormFactorEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    rack_type: Annotated['RackTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rack_type_id: ID | None
    name: StrFilterLookup[str] | None
    facility_id: StrFilterLookup[str] | None
    site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    site_id: ID | None
    location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    location_id: Annotated['TreeNodeFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    group: Annotated['RackGroupFilter', strawberry.lazy('dcim.graphql.filters')] | None
    group_id: ID | None
    status: BaseFilterLookup[Annotated['RackStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    role: Annotated['RackRoleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    role_id: ID | None
    serial: StrFilterLookup[str] | None
    asset_tag: StrFilterLookup[str] | None
    airflow: BaseFilterLookup[Annotated['RackAirflowEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class RackGroupFilter(OrganizationalModelFilter):
    ...
class RackReservationFilter(TenancyFilterMixin, PrimaryModelFilter):
    rack: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    rack_id: ID | None
    units: Annotated['IntegerArrayLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    unit_count: ComparisonFilterLookup[int] | None
    user: Annotated['UserFilter', strawberry.lazy('users.graphql.filters')] | None
    user_id: ID | None
    description: StrFilterLookup[str] | None
    status: BaseFilterLookup[Annotated['RackReservationStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
class RackRoleFilter(OrganizationalModelFilter):
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
class RearPortFilter(ModularComponentFilterMixin, CabledObjectModelFilterMixin, NetBoxModelFilter):
    type: BaseFilterLookup[Annotated['PortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
    positions: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class RearPortTemplateFilter(ModularComponentTemplateFilterMixin, ChangeLoggedModelFilter):
    type: BaseFilterLookup[Annotated['PortTypeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    color: BaseFilterLookup[Annotated['ColorEnum', strawberry.lazy('netbox.graphql.enums')]] | None
    positions: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class RegionFilter(ContactFilterMixin, NestedGroupModelFilter):
    prefixes: Annotated['PrefixFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class SiteFilter(ContactFilterMixin, ImageAttachmentFilterMixin, TenancyFilterMixin, PrimaryModelFilter):
    name: StrFilterLookup[str] | None
    slug: StrFilterLookup[str] | None
    status: BaseFilterLookup[Annotated['SiteStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    region: Annotated['RegionFilter', strawberry.lazy('dcim.graphql.filters')] | None
    region_id: Annotated['TreeNodeFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    group: Annotated['SiteGroupFilter', strawberry.lazy('dcim.graphql.filters')] | None
    group_id: Annotated['TreeNodeFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    facility: StrFilterLookup[str] | None
    asns: Annotated['ASNFilter', strawberry.lazy('ipam.graphql.filters')] | None
    time_zone: StrFilterLookup[str] | None
    physical_address: StrFilterLookup[str] | None
    shipping_address: StrFilterLookup[str] | None
    latitude: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    longitude: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    prefixes: Annotated['PrefixFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class SiteGroupFilter(ContactFilterMixin, NestedGroupModelFilter):
    prefixes: Annotated['PrefixFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class VirtualChassisFilter(PrimaryModelFilter):
    master: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    master_id: ID | None
    name: StrFilterLookup[str] | None
    domain: StrFilterLookup[str] | None
    members: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    member_count: FilterLookup[int] | None
class VirtualDeviceContextFilter(TenancyFilterMixin, PrimaryModelFilter):
    device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_id: ID | None
    name: StrFilterLookup[str] | None
    status: BaseFilterLookup[Annotated['VirtualDeviceContextStatusEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    identifier: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    primary_ip4: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip4_id: ID | None
    primary_ip6: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip6_id: ID | None
    comments: StrFilterLookup[str] | None
    interfaces: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
