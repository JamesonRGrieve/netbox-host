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
from netbox.api.serializers import NestedGroupModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
_T = TypeVar('_T')

__all__ = ('TenantGroupSerializer', 'TenantSerializer')
class TenantGroupSerializer(NestedGroupModelSerializer):
    parent: Any
    tenant_count: int
class TenantSerializer(PrimaryModelSerializer):
    group: Any
    circuit_count: Any
    device_count: Any
    rack_count: Any
    site_count: Any
    ipaddress_count: Any
    prefix_count: Any
    vlan_count: Any
    vrf_count: Any
    virtualmachine_count: Any
    cluster_count: Any
