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
from extras.graphql.mixins import ConfigContextMixin
from extras.graphql.mixins import ContactsMixin
from ipam.graphql.mixins import IPAddressesMixin
from ipam.graphql.mixins import VLANGroupsMixin
from netbox.graphql.scalars import BigInt
from netbox.graphql.types import NetBoxObjectType
from netbox.graphql.types import OrganizationalObjectType
from netbox.graphql.types import PrimaryObjectType
from users.graphql.mixins import OwnerMixin
from virtualization import models
from virtualization.graphql.filters import *
import virtualization.models
import virtualization.models.virtualmachines
_T = TypeVar('_T')

__all__ = ('ClusterGroupType', 'ClusterType', 'ClusterTypeType', 'VMInterfaceType', 'VirtualDiskType', 'VirtualMachineType', 'VirtualMachineTypeType')
class ComponentType(OwnerMixin, NetBoxObjectType):
    virtual_machine: Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]
class ClusterType(ContactsMixin, VLANGroupsMixin, PrimaryObjectType):
    type: Annotated['ClusterTypeType', strawberry.lazy('virtualization.graphql.types')] | None
    group: Annotated['ClusterGroupType', strawberry.lazy('virtualization.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    virtual_machines: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
    devices: list[Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')]]
    def scope(self) -> Any: ...
class ClusterGroupType(ContactsMixin, VLANGroupsMixin, OrganizationalObjectType):
    clusters: list[Annotated['ClusterType', strawberry.lazy('virtualization.graphql.types')]]
class ClusterTypeType(OrganizationalObjectType):
    clusters: list[ClusterType]
class VirtualMachineTypeType(PrimaryObjectType):
    virtual_machine_count: BigInt
    default_platform: Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')] | None
    instances: list[Annotated['VirtualMachineType', strawberry.lazy('virtualization.graphql.types')]]
class VirtualMachineType(ConfigContextMixin, ContactsMixin, PrimaryObjectType):
    interface_count: BigInt
    virtual_disk_count: BigInt
    interface_count: BigInt
    virtual_machine_type: Annotated['VirtualMachineTypeType', strawberry.lazy('virtualization.graphql.types')] | None
    config_template: Annotated['ConfigTemplateType', strawberry.lazy('extras.graphql.types')] | None
    site: Annotated['SiteType', strawberry.lazy('dcim.graphql.types')] | None
    cluster: Annotated['ClusterType', strawberry.lazy('virtualization.graphql.types')] | None
    device: Annotated['DeviceType', strawberry.lazy('dcim.graphql.types')] | None
    tenant: Annotated['TenantType', strawberry.lazy('tenancy.graphql.types')] | None
    platform: Annotated['PlatformType', strawberry.lazy('dcim.graphql.types')] | None
    role: Annotated['DeviceRoleType', strawberry.lazy('dcim.graphql.types')] | None
    primary_ip4: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    primary_ip6: Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')] | None
    interfaces: list[Annotated['VMInterfaceType', strawberry.lazy('virtualization.graphql.types')]]
    services: list[Annotated['ServiceType', strawberry.lazy('ipam.graphql.types')]]
    virtualdisks: list[Annotated['VirtualDiskType', strawberry.lazy('virtualization.graphql.types')]]
    instances: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
class VMInterfaceType(IPAddressesMixin, ComponentType):
    _name: str
    mac_address: str | None
    parent: Annotated['VMInterfaceType', strawberry.lazy('virtualization.graphql.types')] | None
    bridge: Annotated['VMInterfaceType', strawberry.lazy('virtualization.graphql.types')] | None
    untagged_vlan: Annotated['VLANType', strawberry.lazy('ipam.graphql.types')] | None
    vrf: Annotated['VRFType', strawberry.lazy('ipam.graphql.types')] | None
    primary_mac_address: Annotated['MACAddressType', strawberry.lazy('dcim.graphql.types')] | None
    qinq_svlan: Annotated['VLANType', strawberry.lazy('ipam.graphql.types')] | None
    vlan_translation_policy: Annotated['VLANTranslationPolicyType', strawberry.lazy('ipam.graphql.types')] | None
    tagged_vlans: list[Annotated['VLANType', strawberry.lazy('ipam.graphql.types')]]
    bridge_interfaces: list[Annotated['VMInterfaceType', strawberry.lazy('virtualization.graphql.types')]]
    child_interfaces: list[Annotated['VMInterfaceType', strawberry.lazy('virtualization.graphql.types')]]
    mac_addresses: list[Annotated['MACAddressType', strawberry.lazy('dcim.graphql.types')]]
class VirtualDiskType(ComponentType):
    ...
