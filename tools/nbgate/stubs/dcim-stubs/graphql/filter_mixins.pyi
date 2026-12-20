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
from strawberry import ID
from strawberry_django import BaseFilterLookup
from strawberry_django import FilterLookup
from strawberry_django import StrFilterLookup
from core.graphql.filters import ContentTypeFilter
from dcim.graphql.enums import *
_T = TypeVar('_T')

__all__ = ('CabledObjectModelFilterMixin', 'ComponentModelFilterMixin', 'ComponentTemplateFilterMixin', 'InterfaceBaseFilterMixin', 'ModularComponentFilterMixin', 'ModularComponentTemplateFilterMixin', 'RackFilterMixin', 'RenderConfigFilterMixin', 'ScopedFilterMixin')
class ScopedFilterMixin:
    scope_type: Annotated['ContentTypeFilter', strawberry.lazy('core.graphql.filters')] | None
    scope_id: ID | None
    _location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _region: Annotated['RegionFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _site_group: Annotated['SiteGroupFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
class ComponentModelFilterMixin:
    _site: Annotated['SiteFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _location: Annotated['LocationFilter', strawberry.lazy('dcim.graphql.filters')] | None
    _rack: Annotated['RackFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device: Annotated['DeviceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_id: ID | None
    name: StrFilterLookup[str] | None
    label: StrFilterLookup[str] | None
    description: StrFilterLookup[str] | None
class ModularComponentFilterMixin(ComponentModelFilterMixin):
    module: Annotated['ModuleFilter', strawberry.lazy('dcim.graphql.filters')] | None
    module_id: ID | None
    inventory_items: Annotated['InventoryItemFilter', strawberry.lazy('dcim.graphql.filters')] | None
class CabledObjectModelFilterMixin:
    cable: Annotated['CableFilter', strawberry.lazy('dcim.graphql.filters')] | None
    cable_id: ID | None
    cable_end: BaseFilterLookup[Annotated['CableEndEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    mark_connected: FilterLookup[bool] | None
class ComponentTemplateFilterMixin:
    device_type: Annotated['DeviceTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
    device_type_id: ID | None
    name: StrFilterLookup[str] | None
    label: StrFilterLookup[str] | None
    description: StrFilterLookup[str] | None
class ModularComponentTemplateFilterMixin(ComponentTemplateFilterMixin):
    module_type: Annotated['ModuleTypeFilter', strawberry.lazy('dcim.graphql.filters')] | None
class RenderConfigFilterMixin:
    config_template: Annotated['ConfigTemplateFilter', strawberry.lazy('extras.graphql.filters')] | None
    config_template_id: ID | None
class InterfaceBaseFilterMixin:
    enabled: FilterLookup[bool] | None
    mtu: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    mode: BaseFilterLookup[Annotated['InterfaceModeEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    bridge: Annotated['InterfaceFilter', strawberry.lazy('dcim.graphql.filters')] | None
    bridge_id: ID | None
    untagged_vlan: Annotated['VLANFilter', strawberry.lazy('ipam.graphql.filters')] | None
    tagged_vlans: Annotated['VLANFilter', strawberry.lazy('ipam.graphql.filters')] | None
    qinq_svlan: Annotated['VLANFilter', strawberry.lazy('ipam.graphql.filters')] | None
    vlan_translation_policy: Annotated['VLANTranslationPolicyFilter', strawberry.lazy('ipam.graphql.filters')] | None
    primary_mac_address: Annotated['MACAddressFilter', strawberry.lazy('dcim.graphql.filters')] | None
    primary_mac_address_id: ID | None
class RackFilterMixin:
    width: BaseFilterLookup[Annotated['RackWidthEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    u_height: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    starting_unit: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    desc_units: FilterLookup[bool] | None
    outer_width: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    outer_height: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    outer_depth: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    outer_unit: BaseFilterLookup[Annotated['RackDimensionUnitEnum', strawberry.lazy('dcim.graphql.enums')]] | None
    mounting_depth: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
    max_weight: Annotated['IntegerLookup', strawberry.lazy('netbox.graphql.filter_lookups')] | None
