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
from netbox.models import NestedGroupModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from netbox.models.features import ImageAttachmentsMixin
from dcim.choices import *
from dcim.constants import *
import dcim.models
import dcim.models.cables
import dcim.models.devices
import dcim.models.mixins
import dcim.models.power
import dcim.models.racks
import dcim.models.sites
import ipam.models
import ipam.models.vlans
import tenancy.models
import virtualization.models
import virtualization.models.virtualmachines
_T = TypeVar('_T')

__all__ = ('Location', 'Region', 'Site', 'SiteGroup')
class Region(ContactsMixin, NestedGroupModel):
    prefixes: RestrictedRelatedManager[ipam.models.Prefix]
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    def get_site_count(self) -> Any: ...
    sites: RestrictedRelatedManager[dcim.models.sites.Site]
    cachedscopemixin_set: RestrictedRelatedManager[dcim.models.mixins.CachedScopeMixin]
class SiteGroup(ContactsMixin, NestedGroupModel):
    prefixes: RestrictedRelatedManager[ipam.models.Prefix]
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    def get_site_count(self) -> Any: ...
    sites: RestrictedRelatedManager[dcim.models.sites.Site]
    cachedscopemixin_set: RestrictedRelatedManager[dcim.models.mixins.CachedScopeMixin]
class Site(ContactsMixin, ImageAttachmentsMixin, PrimaryModel):
    name: str
    slug: str
    status: str
    def get_status_display(self) -> str: ...
    region: dcim.models.Region | None
    region_id: int | None
    group: dcim.models.SiteGroup | None
    group_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    facility: str
    asns: RestrictedManyToManyManager[ipam.models.ASN]
    time_zone: Any
    physical_address: str
    shipping_address: str
    latitude: decimal.Decimal | None
    longitude: decimal.Decimal | None
    prefixes: RestrictedRelatedManager[ipam.models.Prefix]
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    cabletermination_set: RestrictedRelatedManager[dcim.models.cables.CableTermination]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    powerpanel_set: RestrictedRelatedManager[dcim.models.power.PowerPanel]
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
    locations: RestrictedRelatedManager[dcim.models.sites.Location]
    vlans: RestrictedRelatedManager[ipam.models.vlans.VLAN]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
    cachedscopemixin_set: RestrictedRelatedManager[dcim.models.mixins.CachedScopeMixin]
class Location(ContactsMixin, ImageAttachmentsMixin, NestedGroupModel):
    site: dcim.models.Site
    site_id: int
    status: str
    def get_status_display(self) -> str: ...
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    facility: str
    prefixes: RestrictedRelatedManager[ipam.models.Prefix]
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def get_status_color(self) -> Any: ...
    cabletermination_set: RestrictedRelatedManager[dcim.models.cables.CableTermination]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    powerpanel_set: RestrictedRelatedManager[dcim.models.power.PowerPanel]
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
    cachedscopemixin_set: RestrictedRelatedManager[dcim.models.mixins.CachedScopeMixin]
