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
from netbox.models import ChangeLoggedModel
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from netbox.models.features import CustomFieldsMixin
from netbox.models.features import CustomLinksMixin
from netbox.models.features import TagsMixin
from vpn.choices import *
import django.contrib.contenttypes.models
import ipam.models
import tenancy.models
import vpn.models
import vpn.models.tunnels
_T = TypeVar('_T')

__all__ = ('Tunnel', 'TunnelGroup', 'TunnelTermination')
class TunnelGroup(ContactsMixin, OrganizationalModel):
    tunnels: RestrictedRelatedManager[vpn.models.tunnels.Tunnel]
class Tunnel(ContactsMixin, PrimaryModel):
    name: str
    status: str
    def get_status_display(self) -> str: ...
    group: vpn.models.TunnelGroup | None
    group_id: int | None
    encapsulation: str
    def get_encapsulation_display(self) -> str: ...
    ipsec_profile: vpn.models.IPSecProfile | None
    ipsec_profile_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    tunnel_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    terminations: RestrictedRelatedManager[vpn.models.tunnels.TunnelTermination]
class TunnelTermination(CustomFieldsMixin, CustomLinksMixin, TagsMixin, ChangeLoggedModel):
    tunnel: vpn.models.Tunnel
    tunnel_id: int
    role: str
    def get_role_display(self) -> str: ...
    termination_type: django.contrib.contenttypes.models.ContentType
    termination_type_id: int
    termination_id: int | None
    termination: Any
    termination_id: int
    outside_ip: ipam.models.IPAddress | None
    outside_ip_id: int | None
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def get_role_color(self) -> Any: ...
    def to_objectchange(self, action: Any) -> Any: ...
