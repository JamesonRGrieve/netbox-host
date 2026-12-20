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
from dcim.models.mixins import CachedScopeMixin
from netbox.models import NestedGroupModel
from netbox.models import PrimaryModel
from netbox.models.mixins import DistanceMixin
from wireless.choices import *
from wireless.constants import *
import dcim.models
import dcim.models.device_components
import ipam.models
import tenancy.models
import wireless.models
_T = TypeVar('_T')

__all__ = ('WirelessLAN', 'WirelessLANGroup', 'WirelessLink')
class WirelessAuthenticationBase(models.Model):
    auth_type: str | None
    def get_auth_type_display(self) -> str: ...
    auth_cipher: str | None
    def get_auth_cipher_display(self) -> str: ...
    auth_psk: str
class WirelessLANGroup(NestedGroupModel):
    name: str
    slug: str
    wireless_lans: RestrictedRelatedManager[wireless.models.WirelessLAN]
    wireless_lans: RestrictedRelatedManager[wireless.models.WirelessLAN]
class WirelessLAN(WirelessAuthenticationBase, CachedScopeMixin, PrimaryModel):
    ssid: str
    group: wireless.models.WirelessLANGroup | None
    group_id: int | None
    status: str
    def get_status_display(self) -> str: ...
    vlan: ipam.models.VLAN | None
    vlan_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    interfaces: RestrictedRelatedManager[dcim.models.device_components.Interface]
    interfaces: RestrictedRelatedManager[dcim.models.device_components.Interface]
class WirelessLink(WirelessAuthenticationBase, DistanceMixin, PrimaryModel):
    interface_a: dcim.models.Interface
    interface_a_id: int
    interface_b: dcim.models.Interface
    interface_b_id: int
    ssid: str
    status: str
    def get_status_display(self) -> str: ...
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    _interface_a_device: dcim.models.Device | None
    _interface_a_device_id: int | None
    _interface_b_device: dcim.models.Device | None
    _interface_b_device_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
