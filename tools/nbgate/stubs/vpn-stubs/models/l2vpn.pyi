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
from netbox.models import NetBoxModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
import django.contrib.contenttypes.models
import ipam.models
import tenancy.models
import vpn.models
_T = TypeVar('_T')

__all__ = ('L2VPN', 'L2VPNTermination')
class L2VPN(ContactsMixin, PrimaryModel):
    name: str
    slug: str
    type: str
    def get_type_display(self) -> str: ...
    status: str
    def get_status_display(self) -> str: ...
    identifier: int | None
    import_targets: RestrictedManyToManyManager[ipam.models.RouteTarget]
    export_targets: RestrictedManyToManyManager[ipam.models.RouteTarget]
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    @property
    def can_add_termination(self) -> Any: ...
    terminations: RestrictedRelatedManager[vpn.models.l2vpn.L2VPNTermination]
class L2VPNTermination(NetBoxModel):
    l2vpn: vpn.models.L2VPN
    l2vpn_id: int
    assigned_object_type: django.contrib.contenttypes.models.ContentType
    assigned_object_type_id: int
    assigned_object_id: int
    assigned_object: Any
    assigned_object_id: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def assigned_object_parent(self) -> Any: ...
    @property
    def assigned_object_site(self) -> Any: ...
