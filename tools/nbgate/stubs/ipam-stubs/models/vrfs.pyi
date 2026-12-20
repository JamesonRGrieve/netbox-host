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
from netbox.models import PrimaryModel
from ipam.constants import *
import dcim.models
import dcim.models.device_components
import ipam.models
import ipam.models.ip
import ipam.models.vrfs
import tenancy.models
import virtualization.models
import virtualization.models.virtualmachines
import vpn.models
_T = TypeVar('_T')

__all__ = ('VRF', 'RouteTarget')
class VRF(PrimaryModel):
    name: str
    rd: str | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    enforce_unique: bool
    import_targets: RestrictedManyToManyManager[ipam.models.RouteTarget]
    export_targets: RestrictedManyToManyManager[ipam.models.RouteTarget]
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    interfaces: RestrictedRelatedManager[dcim.models.device_components.Interface]
    prefixes: RestrictedRelatedManager[ipam.models.ip.Prefix]
    ip_ranges: RestrictedRelatedManager[ipam.models.ip.IPRange]
    ip_addresses: RestrictedRelatedManager[ipam.models.ip.IPAddress]
    vminterfaces: RestrictedRelatedManager[virtualization.models.virtualmachines.VMInterface]
class RouteTarget(PrimaryModel):
    name: str
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    def __str__(self) -> str: ...
    importing_vrfs: RestrictedRelatedManager[ipam.models.vrfs.VRF]
    exporting_vrfs: RestrictedRelatedManager[ipam.models.vrfs.VRF]
    importing_l2vpns: RestrictedRelatedManager[vpn.models.l2vpn.L2VPN]
    exporting_l2vpns: RestrictedRelatedManager[vpn.models.l2vpn.L2VPN]
