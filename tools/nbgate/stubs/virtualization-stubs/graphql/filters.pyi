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
from dcim.graphql.filter_mixins import InterfaceBaseFilterMixin
from dcim.graphql.filter_mixins import RenderConfigFilterMixin
from dcim.graphql.filter_mixins import ScopedFilterMixin
from extras.graphql.filter_mixins import ConfigContextFilterMixin
from netbox.graphql.filter_mixins import ImageAttachmentFilterMixin
from netbox.graphql.filters import NetBoxModelFilter
from netbox.graphql.filters import OrganizationalModelFilter
from netbox.graphql.filters import PrimaryModelFilter
from tenancy.graphql.filter_mixins import ContactFilterMixin
from tenancy.graphql.filter_mixins import TenancyFilterMixin
from virtualization.graphql.filter_mixins import VMComponentFilterMixin
_T = TypeVar('_T')

__all__ = ('ClusterFilter', 'ClusterGroupFilter', 'ClusterTypeFilter', 'VMInterfaceFilter', 'VirtualDiskFilter', 'VirtualMachineFilter', 'VirtualMachineTypeFilter')
class ClusterFilter(ContactFilterMixin, ScopedFilterMixin, TenancyFilterMixin, PrimaryModelFilter):
    name: StrFilterLookup[str] | None
    type: Annotated['ClusterTypeFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    type_id: ID | None
    group: Annotated['ClusterGroupFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    group_id: ID | None
    status: BaseFilterLookup[Annotated['ClusterStatusEnum', strawberry.lazy('virtualization.graphql.enums')]] | None
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class ClusterGroupFilter(ContactFilterMixin, OrganizationalModelFilter):
    vlan_groups: Annotated['VLANGroupFilter', strawberry.lazy('ipam.graphql.filters')] | None
class ClusterTypeFilter(OrganizationalModelFilter):
    ...
class VirtualMachineTypeFilter(ImageAttachmentFilterMixin, PrimaryModelFilter):
    default_platform: Annotated['PlatformFilter', strawberry.lazy('dcim.graphql.filters')] | None
    default_platform_id: ID | None
    default_vcpus: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    default_memory: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    instances: Annotated['VirtualMachineFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    virtual_machine_count: ComparisonFilterLookup[int] | None
class VirtualMachineFilter(ContactFilterMixin, ImageAttachmentFilterMixin, RenderConfigFilterMixin, ConfigContextFilterMixin, TenancyFilterMixin, PrimaryModelFilter):
    name: StrFilterLookup[str] | None
    virtual_machine_type: Annotated['VirtualMachineTypeFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    site_id: ID | None
    cluster: Annotated['ClusterFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    cluster_id: ID | None
    device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_id: ID | None
    platform: Annotated['PlatformFilter', strawberry.lazy('dcim.graphql.filters')] | None
    platform_id: ID | None
    status: BaseFilterLookup[Annotated['VirtualMachineStatusEnum', strawberry.lazy('virtualization.graphql.enums')]] | None
    role: Annotated['DeviceRoleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    role_id: ID | None
    primary_ip4: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip4_id: ID | None
    primary_ip6: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_ip6_id: ID | None
    vcpus: Annotated['FloatLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    memory: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    disk: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    serial: StrFilterLookup[str] | None
    interface_count: FilterLookup[int] | None
    virtual_disk_count: FilterLookup[int] | None
    interfaces: Annotated['VMInterfaceFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    services: Annotated['ServiceFilter', strawberry.lazy('ipam.graphql.filters')] | None
    virtual_disks: Annotated['VirtualDiskFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    start_on_boot: BaseFilterLookup[Annotated['VirtualMachineStartOnBootEnum', strawberry.lazy('virtualization.graphql.enums')]] | None
class VMInterfaceFilter(InterfaceBaseFilterMixin, VMComponentFilterMixin, NetBoxModelFilter):
    ip_addresses: Annotated['IPAddressFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vrf: Annotated['VRFFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vrf_id: ID | None
    parent: Annotated['VMInterfaceFilter', strawberry.lazy('virtualization.graphql.filters')] | None
    parent_id: ID | None
    fhrp_group_assignments: Annotated['FHRPGroupAssignmentFilter', strawberry.lazy('ipam.graphql.filters')] | None
    tunnel_terminations: Annotated['TunnelTerminationFilter', strawberry.lazy('vpn.graphql.filters')] | None
    l2vpn_terminations: Annotated['L2VPNFilter', strawberry.lazy('vpn.graphql.filters')] | None
    mac_addresses: Annotated['MACAddressFilter', strawberry.lazy('dcim.graphql.filters')] | None
class VirtualDiskFilter(VMComponentFilterMixin, NetBoxModelFilter):
    size: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
