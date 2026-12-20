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
from netbox.models import NestedGroupModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
import dcim.models
import dcim.models.cables
import dcim.models.devices
import dcim.models.power
import dcim.models.racks
import dcim.models.sites
import ipam.models
import ipam.models.asns
import ipam.models.ip
import ipam.models.vlans
import ipam.models.vrfs
import tenancy.models
import tenancy.models.tenants
import virtualization.models
import virtualization.models.clusters
import virtualization.models.virtualmachines
import vpn.models
import vpn.models.tunnels
import wireless.models
_T = TypeVar('_T')

__all__ = ('Tenant', 'TenantGroup')
class TenantGroup(NestedGroupModel):
    name: str
    slug: str
    tenants: RestrictedRelatedManager[tenancy.models.tenants.Tenant]
class Tenant(ContactsMixin, PrimaryModel):
    name: str
    slug: str
    group: tenancy.models.TenantGroup | None
    group_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    cables: RestrictedRelatedManager[dcim.models.cables.Cable]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    vdcs: RestrictedRelatedManager[dcim.models.devices.VirtualDeviceContext]
    power_feeds: RestrictedRelatedManager[dcim.models.power.PowerFeed]
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
    rackreservations: RestrictedRelatedManager[dcim.models.racks.RackReservation]
    sites: RestrictedRelatedManager[dcim.models.sites.Site]
    locations: RestrictedRelatedManager[dcim.models.sites.Location]
    asn_ranges: RestrictedRelatedManager[ipam.models.asns.ASNRange]
    asns: RestrictedRelatedManager[ipam.models.asns.ASN]
    aggregates: RestrictedRelatedManager[ipam.models.ip.Aggregate]
    prefixes: RestrictedRelatedManager[ipam.models.ip.Prefix]
    ip_ranges: RestrictedRelatedManager[ipam.models.ip.IPRange]
    ip_addresses: RestrictedRelatedManager[ipam.models.ip.IPAddress]
    vlan_groups: RestrictedRelatedManager[ipam.models.vlans.VLANGroup]
    vlans: RestrictedRelatedManager[ipam.models.vlans.VLAN]
    vrfs: RestrictedRelatedManager[ipam.models.vrfs.VRF]
    route_targets: RestrictedRelatedManager[ipam.models.vrfs.RouteTarget]
    clusters: RestrictedRelatedManager[virtualization.models.clusters.Cluster]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
    l2vpns: RestrictedRelatedManager[vpn.models.l2vpn.L2VPN]
    tunnels: RestrictedRelatedManager[vpn.models.tunnels.Tunnel]
    wireless_lans: RestrictedRelatedManager[wireless.models.WirelessLAN]
    wireless_links: RestrictedRelatedManager[wireless.models.WirelessLink]
