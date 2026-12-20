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
import strawberry_django
from core.graphql.mixins import ChangelogMixin
from dcim import models
from extras.graphql.mixins import ConfigContextMixin
from extras.graphql.mixins import ContactsMixin
from extras.graphql.mixins import ImageAttachmentsMixin
from ipam.graphql.mixins import IPAddressesMixin
from ipam.graphql.mixins import VLANGroupsMixin
from netbox.graphql.scalars import BigInt
from netbox.graphql.types import BaseObjectType
from netbox.graphql.types import NestedGroupObjectType
from netbox.graphql.types import NetBoxObjectType
from netbox.graphql.types import OrganizationalObjectType
from netbox.graphql.types import PrimaryObjectType
from users.graphql.mixins import OwnerMixin
from dcim.graphql.mixins import CabledObjectMixin
from dcim.graphql.mixins import PathEndpointMixin
from dcim.graphql.filters import *
import dcim.models
import dcim.models.device_component_templates
import dcim.models.devices
import dcim.models.modules
import dcim.models.racks
_T = TypeVar('_T')

__all__ = ('CableBundleType', 'CableType', 'ComponentType', 'ConsolePortTemplateType', 'ConsolePortType', 'ConsoleServerPortTemplateType', 'ConsoleServerPortType', 'DeviceBayTemplateType', 'DeviceBayType', 'DeviceRoleType', 'DeviceType', 'DeviceTypeType', 'FrontPortTemplateType', 'FrontPortType', 'InterfaceTemplateType', 'InterfaceType', 'InventoryItemRoleType', 'InventoryItemTemplateType', 'InventoryItemType', 'LocationType', 'MACAddressType', 'ManufacturerType', 'ModularComponentType', 'ModuleBayTemplateType', 'ModuleBayType', 'ModuleType', 'ModuleTypeProfileType', 'ModuleTypeType', 'PlatformType', 'PowerFeedType', 'PowerOutletTemplateType', 'PowerOutletType', 'PowerPanelType', 'PowerPortTemplateType', 'PowerPortType', 'RackGroupType', 'RackReservationType', 'RackRoleType', 'RackType', 'RackTypeType', 'RearPortTemplateType', 'RearPortType', 'RegionType', 'SiteGroupType', 'SiteType', 'VirtualChassisType', 'VirtualDeviceContextType')
class ComponentType(OwnerMixin, NetBoxObjectType):
    device: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]
class ModularComponentType(ComponentType):
    module: Annotated['ModuleType', strawberry.lazy('dcim.graphql.types')] | None
class ComponentTemplateType(ChangelogMixin, BaseObjectType):
    device_type: Annotated['DeviceTypeType', strawberry.lazy('dcim.graphql.types')]
class ModularComponentTemplateType(ComponentTemplateType):
    device_type: Annotated['DeviceTypeType', strawberry.lazy('dcim.graphql.types')] | None
    module_type: Annotated['ModuleTypeType', strawberry.lazy('dcim.graphql.types')] | None
class CableBundleType(PrimaryObjectType):
    cables: list[Annotated['CableType', strawberry.lazy('dcim.graphql.types')]]
class CableTerminationType(NetBoxObjectType):
    cable: Annotated['CableType', strawberry.lazy('dcim.graphql.types')] | None
    termination: Annotated[Annotated['CircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('CableTerminationTerminationType')] | None
class CableType(PrimaryObjectType):
    color: str
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    bundle: Annotated['CableBundleType', strawberry.lazy('dcim.graphql.types')] | None
    terminations: list[CableTerminationType]
    a_terminations: list[Annotated[Annotated['CircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('CableTerminationTerminationType')]]
    b_terminations: list[Annotated[Annotated['CircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('CableTerminationTerminationType')]]
class ConsolePortType(ModularComponentType, CabledObjectMixin, PathEndpointMixin):
    ...
class ConsolePortTemplateType(ModularComponentTemplateType):
    ...
class ConsoleServerPortType(ModularComponentType, CabledObjectMixin, PathEndpointMixin):
    ...
class ConsoleServerPortTemplateType(ModularComponentTemplateType):
    ...
class DeviceType(ConfigContextMixin, ImageAttachmentsMixin, ContactsMixin, PrimaryObjectType):
    console_port_count: BigInt
    console_server_port_count: BigInt
    power_port_count: BigInt
    power_outlet_count: BigInt
    interface_count: BigInt
    front_port_count: BigInt
    rear_port_count: BigInt
    device_bay_count: BigInt
    module_bay_count: BigInt
    inventory_item_count: BigInt
    config_template: Annotated['ConfigTemplateType', strawberry.lazy('extras.graphql.types')] | None
    device_type: Annotated['DeviceTypeType', strawberry.lazy('dcim.graphql.types')]
    role: Annotated['DeviceRoleType', strawberry.lazy('dcim.graphql.types')]
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    platform: Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')] | None
    site: Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]
    location: Annotated['LocationType', strawberry.lazy('dcim.graphql.types')] | None
    rack: Annotated['RackType', strawberry.lazy('dcim.graphql.types')] | None
    primary_ip4: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    primary_ip6: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    oob_ip: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    cluster: Annotated['ClusterType', strawberry.lazy('virtualization.graphql.types')] | None
    virtual_chassis: Annotated['VirtualChassisType', strawberry.lazy('dcim.graphql.types')] | None
    virtual_machines: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
    modules: list[Annotated['ModuleType', strawberry.lazy('dcim.graphql.types')]]
    interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
    rearports: list[Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')]]
    consoleports: list[Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')]]
    powerports: list[Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')]]
    cabletermination_set: list[Annotated['CableTerminationType', strawberry.lazy('dcim.graphql.types')]]
    consoleserverports: list[Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')]]
    poweroutlets: list[Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')]]
    frontports: list[Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')]]
    devicebays: list[Annotated['DeviceBayType', strawberry.lazy('dcim.graphql.types')]]
    modulebays: list[Annotated['ModuleBayType', strawberry.lazy('dcim.graphql.types')]]
    services: list[Annotated['ServiceType', strawberry.lazy('ipam.graphql.types')]]
    inventoryitems: list[Annotated['InventoryItemType', strawberry.lazy('dcim.graphql.types')]]
    vdcs: list[Annotated['VirtualDeviceContextType', strawberry.lazy('dcim.graphql.types')]]
    def vc_master_for(self) -> Any: ...
    def parent_bay(self) -> Any: ...
    port_mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
    instances: RestrictedRelatedManager[dcim.models.devices.Device]
class DeviceBayType(ComponentType):
    installed_device: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')] | None
class DeviceBayTemplateType(ComponentTemplateType):
    ...
class InventoryItemTemplateType(ComponentTemplateType):
    role: Annotated['InventoryItemRoleType', strawberry.lazy('dcim.graphql.types')] | None
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')]
    def parent(self) -> Any: ...
    child_items: list[Annotated['InventoryItemTemplateType', strawberry.lazy('dcim.graphql.types')]]
    component: Annotated[Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('InventoryItemTemplateComponentType')] | None
class DeviceRoleType(NestedGroupObjectType):
    parent: Annotated['DeviceRoleType', strawberry.lazy('dcim.graphql.types')] | None
    children: list[Annotated['DeviceRoleType', strawberry.lazy('dcim.graphql.types')]]
    color: str
    config_template: Annotated['ConfigTemplateType', strawberry.lazy('extras.graphql.types')] | None
    virtual_machines: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
class DeviceTypeType(PrimaryObjectType):
    console_port_template_count: BigInt
    console_server_port_template_count: BigInt
    power_port_template_count: BigInt
    power_outlet_template_count: BigInt
    interface_template_count: BigInt
    front_port_template_count: BigInt
    rear_port_template_count: BigInt
    device_bay_template_count: BigInt
    module_bay_template_count: BigInt
    inventory_item_template_count: BigInt
    device_count: BigInt
    front_image: strawberry_django.fields.types.DjangoImageType | None
    rear_image: strawberry_django.fields.types.DjangoImageType | None
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')]
    default_platform: Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')] | None
    frontporttemplates: list[Annotated['FrontPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    modulebaytemplates: list[Annotated['ModuleBayTemplateType', strawberry.lazy('dcim.graphql.types')]]
    instances: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
    poweroutlettemplates: list[Annotated['PowerOutletTemplateType', strawberry.lazy('dcim.graphql.types')]]
    powerporttemplates: list[Annotated['PowerPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    inventoryitemtemplates: list[Annotated['InventoryItemTemplateType', strawberry.lazy('dcim.graphql.types')]]
    rearporttemplates: list[Annotated['RearPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    consoleserverporttemplates: list[Annotated['ConsoleServerPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    interfacetemplates: list[Annotated['InterfaceTemplateType', strawberry.lazy('dcim.graphql.types')]]
    devicebaytemplates: list[Annotated['DeviceBayTemplateType', strawberry.lazy('dcim.graphql.types')]]
    consoleporttemplates: list[Annotated['ConsolePortTemplateType', strawberry.lazy('dcim.graphql.types')]]
class FrontPortType(ModularComponentType, CabledObjectMixin):
    color: str
    mappings: list[Annotated['PortMappingType', strawberry.lazy('dcim.graphql.types')]]
class FrontPortTemplateType(ModularComponentTemplateType):
    color: str
    mappings: list[Annotated['PortMappingTemplateType', strawberry.lazy('dcim.graphql.types')]]
class MACAddressType(PrimaryObjectType):
    mac_address: str
    def assigned_object(self) -> Any: ...
class InterfaceType(IPAddressesMixin, ModularComponentType, CabledObjectMixin, PathEndpointMixin):
    _name: str
    speed: BigInt | None
    wwn: str | None
    parent: Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | None
    bridge: Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | None
    lag: Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | None
    wireless_link: Annotated['WirelessLinkType', strawberry.lazy('wireless.graphql.types')] | None
    untagged_vlan: Annotated['VLANType', strawberry.lazy('ipam.graphql.types')] | None
    vrf: Annotated['VRFType', strawberry.lazy('ipam.graphql.types')] | None
    primary_mac_address: Annotated['MACAddressType', strawberry.lazy('dcim.graphql.types')] | None
    qinq_svlan: Annotated['VLANType', strawberry.lazy('ipam.graphql.types')] | None
    vlan_translation_policy: Annotated['VLANTranslationPolicyType', strawberry.lazy('ipam.graphql.types')] | None
    l2vpn_termination: Annotated['L2VPNTerminationType', strawberry.lazy('vpn.graphql.types')] | None
    vdcs: list[Annotated['VirtualDeviceContextType', strawberry.lazy('dcim.graphql.types')]]
    tagged_vlans: list[Annotated['VLANType', strawberry.lazy('ipam.graphql.types')]]
    bridge_interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
    wireless_lans: list[Annotated['WirelessLANType', strawberry.lazy('wireless.graphql.types')]]
    member_interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
    child_interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
    mac_addresses: list[Annotated['MACAddressType', strawberry.lazy('dcim.graphql.types')]]
class InterfaceTemplateType(ModularComponentTemplateType):
    _name: str
    bridge: Annotated['InterfaceTemplateType', strawberry.lazy('dcim.graphql.types')] | None
    bridge_interfaces: list[Annotated['InterfaceTemplateType', strawberry.lazy('dcim.graphql.types')]]
class InventoryItemType(ComponentType):
    role: Annotated['InventoryItemRoleType', strawberry.lazy('dcim.graphql.types')] | None
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')] | None
    child_items: list[Annotated['InventoryItemType', strawberry.lazy('dcim.graphql.types')]]
    def parent(self) -> Any: ...
    component: Annotated[Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('InventoryItemComponentType')] | None
class InventoryItemRoleType(OrganizationalObjectType):
    color: str
    inventory_items: list[Annotated['InventoryItemType', strawberry.lazy('dcim.graphql.types')]]
    inventory_item_templates: list[Annotated['InventoryItemTemplateType', strawberry.lazy('dcim.graphql.types')]]
class LocationType(VLANGroupsMixin, ImageAttachmentsMixin, ContactsMixin, NestedGroupObjectType):
    site: Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    parent: Annotated['LocationType', strawberry.lazy('dcim.graphql.types')] | None
    powerpanel_set: list[Annotated['PowerPanelType', strawberry.lazy('dcim.graphql.types')]]
    cabletermination_set: list[Annotated['CableTerminationType', strawberry.lazy('dcim.graphql.types')]]
    racks: list[Annotated['RackType', strawberry.lazy('dcim.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
    children: list[Annotated['LocationType', strawberry.lazy('dcim.graphql.types')]]
    def clusters(self) -> Any: ...
    def circuit_terminations(self) -> Any: ...
class ManufacturerType(OrganizationalObjectType, ContactsMixin):
    platforms: list[Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')]]
    device_types: list[Annotated['DeviceTypeType', strawberry.lazy('dcim.graphql.types')]]
    inventory_item_templates: list[Annotated['InventoryItemTemplateType', strawberry.lazy('dcim.graphql.types')]]
    inventory_items: list[Annotated['InventoryItemType', strawberry.lazy('dcim.graphql.types')]]
    module_types: list[Annotated['ModuleTypeType', strawberry.lazy('dcim.graphql.types')]]
class ModuleType(PrimaryObjectType):
    device: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]
    module_bay: Annotated['ModuleBayType', strawberry.lazy('dcim.graphql.types')]
    module_type: Annotated['ModuleTypeType', strawberry.lazy('dcim.graphql.types')]
    interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
    powerports: list[Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')]]
    consoleserverports: list[Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')]]
    consoleports: list[Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')]]
    poweroutlets: list[Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')]]
    rearports: list[Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')]]
    frontports: list[Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')]]
    port_mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
    instances: RestrictedRelatedManager[dcim.models.modules.Module]
class ModuleBayType(ModularComponentType):
    installed_module: Annotated['ModuleType', strawberry.lazy('dcim.graphql.types')] | None
    children: list[Annotated['ModuleBayType', strawberry.lazy('dcim.graphql.types')]]
    def parent(self) -> Any: ...
class ModuleBayTemplateType(ModularComponentTemplateType):
    ...
class ModuleTypeProfileType(PrimaryObjectType):
    module_types: list[Annotated['ModuleType', strawberry.lazy('dcim.graphql.types')]]
class ModuleTypeType(PrimaryObjectType):
    module_count: BigInt
    profile: Annotated['ModuleTypeProfileType', strawberry.lazy('dcim.graphql.types')] | None
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')]
    frontporttemplates: list[Annotated['FrontPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    consoleserverporttemplates: list[Annotated['ConsoleServerPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    interfacetemplates: list[Annotated['InterfaceTemplateType', strawberry.lazy('dcim.graphql.types')]]
    powerporttemplates: list[Annotated['PowerPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    poweroutlettemplates: list[Annotated['PowerOutletTemplateType', strawberry.lazy('dcim.graphql.types')]]
    rearporttemplates: list[Annotated['RearPortTemplateType', strawberry.lazy('dcim.graphql.types')]]
    instances: list[Annotated['ModuleType', strawberry.lazy('dcim.graphql.types')]]
    consoleporttemplates: list[Annotated['ConsolePortTemplateType', strawberry.lazy('dcim.graphql.types')]]
class PlatformType(NestedGroupObjectType):
    parent: Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')] | None
    children: list[Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')]]
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')] | None
    config_template: Annotated['ConfigTemplateType', strawberry.lazy('extras.graphql.types')] | None
    virtual_machines: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
class PortMappingType(ModularComponentTemplateType):
    front_port: Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')]
    rear_port: Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')]
class PortMappingTemplateType(ModularComponentTemplateType):
    front_port: Annotated['FrontPortTemplateType', strawberry.lazy('dcim.graphql.types')]
    rear_port: Annotated['RearPortTemplateType', strawberry.lazy('dcim.graphql.types')]
class PowerFeedType(CabledObjectMixin, PathEndpointMixin, PrimaryObjectType):
    power_panel: Annotated['PowerPanelType', strawberry.lazy('dcim.graphql.types')]
    rack: Annotated['RackType', strawberry.lazy('dcim.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
class PowerOutletType(ModularComponentType, CabledObjectMixin, PathEndpointMixin):
    power_port: Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | None
    color: str
class PowerOutletTemplateType(ModularComponentTemplateType):
    power_port: Annotated['PowerPortTemplateType', strawberry.lazy('dcim.graphql.types')] | None
    color: str
class PowerPanelType(ContactsMixin, PrimaryObjectType):
    site: Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]
    location: Annotated['LocationType', strawberry.lazy('dcim.graphql.types')] | None
    powerfeeds: list[Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')]]
class PowerPortType(ModularComponentType, CabledObjectMixin, PathEndpointMixin):
    poweroutlets: list[Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')]]
class PowerPortTemplateType(ModularComponentTemplateType):
    poweroutlet_templates: list[Annotated['PowerOutletTemplateType', strawberry.lazy('dcim.graphql.types')]]
class RackGroupType(OrganizationalObjectType):
    racks: list[Annotated['RackType', strawberry.lazy('dcim.graphql.types')]]
class RackTypeType(ImageAttachmentsMixin, PrimaryObjectType):
    rack_count: BigInt
    manufacturer: Annotated['ManufacturerType', strawberry.lazy('dcim.graphql.types')]
class RackType(VLANGroupsMixin, ImageAttachmentsMixin, ContactsMixin, PrimaryObjectType):
    site: Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]
    location: Annotated['LocationType', strawberry.lazy('dcim.graphql.types')] | None
    group: Annotated['RackGroupType', strawberry.lazy('dcim.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    role: Annotated['RackRoleType', strawberry.lazy('dcim.graphql.types')] | None
    rack_type: Annotated['RackTypeType', strawberry.lazy('dcim.graphql.types')] | None
    reservations: list[Annotated['RackReservationType', strawberry.lazy('dcim.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
    powerfeeds: list[Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')]]
    cabletermination_set: list[Annotated['CableTerminationType', strawberry.lazy('dcim.graphql.types')]]
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
class RackReservationType(PrimaryObjectType):
    units: list[int]
    rack: Annotated['RackType', strawberry.lazy('dcim.graphql.types')]
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    user: Annotated['UserType', strawberry.lazy('users.graphql.types')]
    @classmethod
    def get_queryset(cls, queryset: Any, info: Any, **kwargs: Any) -> Any: ...
    def unit_count(self) -> Any: ...
class RackRoleType(OrganizationalObjectType):
    color: str
    racks: list[Annotated['RackType', strawberry.lazy('dcim.graphql.types')]]
class RearPortType(ModularComponentType, CabledObjectMixin):
    color: str
    mappings: list[Annotated['PortMappingType', strawberry.lazy('dcim.graphql.types')]]
class RearPortTemplateType(ModularComponentTemplateType):
    color: str
    mappings: list[Annotated['PortMappingTemplateType', strawberry.lazy('dcim.graphql.types')]]
class RegionType(VLANGroupsMixin, ContactsMixin, NestedGroupObjectType):
    sites: list[Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]]
    children: list[Annotated['RegionType', strawberry.lazy('dcim.graphql.types')]]
    def parent(self) -> Any: ...
    def clusters(self) -> Any: ...
    def circuit_terminations(self) -> Any: ...
class SiteType(VLANGroupsMixin, ImageAttachmentsMixin, ContactsMixin, PrimaryObjectType):
    time_zone: str | None
    region: Annotated['RegionType', strawberry.lazy('dcim.graphql.types')] | None
    group: Annotated['SiteGroupType', strawberry.lazy('dcim.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    prefixes: list[Annotated['PrefixType', strawberry.lazy('ipam.graphql.types')]]
    virtual_machines: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
    racks: list[Annotated['RackType', strawberry.lazy('dcim.graphql.types')]]
    cabletermination_set: list[Annotated['CableTerminationType', strawberry.lazy('dcim.graphql.types')]]
    powerpanel_set: list[Annotated['PowerPanelType', strawberry.lazy('dcim.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
    locations: list[Annotated['LocationType', strawberry.lazy('dcim.graphql.types')]]
    asns: list[Annotated['ASNType', strawberry.lazy('ipam.graphql.types')]]
    vlans: list[Annotated['VLANType', strawberry.lazy('ipam.graphql.types')]]
    def clusters(self) -> Any: ...
    def circuit_terminations(self) -> Any: ...
class SiteGroupType(VLANGroupsMixin, ContactsMixin, NestedGroupObjectType):
    sites: list[Annotated['SiteType', strawberry.lazy('dcim.graphql.types')]]
    children: list[Annotated['SiteGroupType', strawberry.lazy('dcim.graphql.types')]]
    def parent(self) -> Any: ...
    def clusters(self) -> Any: ...
    def circuit_terminations(self) -> Any: ...
class VirtualChassisType(PrimaryObjectType):
    member_count: BigInt
    master: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')] | None
    members: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
class VirtualDeviceContextType(PrimaryObjectType):
    device: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')] | None
    primary_ip4: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    primary_ip6: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    interfaces: list[Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')]]
