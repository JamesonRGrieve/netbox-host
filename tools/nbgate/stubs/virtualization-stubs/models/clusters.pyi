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
from dcim.models import Device
from dcim.models.mixins import CachedScopeMixin
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from virtualization.choices import *
import dcim.models
import dcim.models.devices
import ipam.models
import tenancy.models
import virtualization.models
import virtualization.models.virtualmachines
_T = TypeVar('_T')

__all__ = ('Cluster', 'ClusterGroup', 'ClusterType')
class ClusterType(OrganizationalModel):
    ...
class ClusterGroup(ContactsMixin, OrganizationalModel):
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
class Cluster(ContactsMixin, CachedScopeMixin, PrimaryModel):
    name: str
    type: ClusterType
    type_id: int
    group: ClusterGroup | None
    group_id: int | None
    status: str
    def get_status_display(self) -> str: ...
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    virtual_machines: RestrictedRelatedManager[virtualization.models.virtualmachines.VirtualMachine]
