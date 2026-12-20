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
from django.contrib.contenttypes.models import ContentType
from dcim.models import Site
from netbox.models import NetBoxModel
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from ipam.choices import *
from ipam.constants import *
import dcim.models
import dcim.models.device_components
import django.contrib.contenttypes.models
import ipam.models
import ipam.models.ip
import ipam.models.vlans
import tenancy.models
import vpn.models
import wireless.models
_T = TypeVar('_T')

__all__ = ('VLAN', 'VLANGroup', 'VLANTranslationPolicy', 'VLANTranslationRule')
def default_vid_ranges() -> Any: ...
class VLANGroup(OrganizationalModel):
    name: str
    slug: str
    scope_type: django.contrib.contenttypes.models.ContentType | None
    scope_type_id: int | None
    scope_id: int | None
    scope: Any
    scope_id: int
    vid_ranges: list[Any]
    total_vlan_ids: int
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    def get_available_vids(self) -> Any: ...
    def get_next_available_vid(self) -> Any: ...
    def get_child_vlans(self) -> Any: ...
    @property
    def vid_ranges_items(self) -> Any: ...
    @property
    def vid_ranges_list(self) -> Any: ...
    vlans: RestrictedRelatedManager[ipam.models.vlans.VLAN]
class VLAN(PrimaryModel):
    site: dcim.models.Site | None
    site_id: int | None
    group: ipam.models.VLANGroup | None
    group_id: int | None
    vid: int
    name: str
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    status: str
    def get_status_display(self) -> str: ...
    role: ipam.models.Role | None
    role_id: int | None
    qinq_svlan: VLAN | None
    qinq_svlan_id: int | None
    qinq_role: str | None
    def get_qinq_role_display(self) -> str: ...
    l2vpn_terminations: RestrictedRelatedManager[vpn.models.L2VPNTermination]
    clone_fields: list[str]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    def get_qinq_role_color(self) -> Any: ...
    def get_interfaces(self) -> Any: ...
    def get_vminterfaces(self) -> Any: ...
    @property
    def l2vpn_termination(self) -> Any: ...
    qinq_cvlans: RestrictedRelatedManager[ipam.models.vlans.VLAN]
    prefixes: RestrictedRelatedManager[ipam.models.ip.Prefix]
    wirelesslan_set: RestrictedRelatedManager[wireless.models.WirelessLAN]
class VLANTranslationPolicy(PrimaryModel):
    name: str
    def __str__(self) -> str: ...
    baseinterface_set: RestrictedRelatedManager[dcim.models.device_components.BaseInterface]
class VLANTranslationRule(NetBoxModel):
    policy: VLANTranslationPolicy
    policy_id: int
    description: str
    local_vid: int
    remote_vid: int
    prerequisite_models: tuple[str, ...]
    clone_fields: list[str]
    def __str__(self) -> str: ...
    def to_objectchange(self, action: Any) -> Any: ...
