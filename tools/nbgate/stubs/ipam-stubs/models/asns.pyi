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
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
import dcim.models
import dcim.models.sites
import ipam.models
import tenancy.models
_T = TypeVar('_T')

__all__ = ('ASN', 'ASNRange')
class ASNRange(OrganizationalModel):
    name: str
    slug: str
    rir: ipam.models.RIR
    rir_id: int
    start: int
    end: int
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    def __str__(self) -> str: ...
    @property
    def range(self) -> Any: ...
    @property
    def start_asdot(self) -> Any: ...
    @property
    def end_asdot(self) -> Any: ...
    def range_as_string(self) -> Any: ...
    def range_as_string_with_asdot(self) -> Any: ...
    def get_child_asns(self) -> Any: ...
    def get_available_asns(self) -> Any: ...
class ASN(ContactsMixin, PrimaryModel):
    rir: ipam.models.RIR
    rir_id: int
    asn: int
    role: ipam.models.Role | None
    role_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def asn_asdot(self) -> Any: ...
    @property
    def asn_with_asdot(self) -> Any: ...
    @property
    def prefixed_name(self) -> Any: ...
    sites: RestrictedRelatedManager[dcim.models.sites.Site]
