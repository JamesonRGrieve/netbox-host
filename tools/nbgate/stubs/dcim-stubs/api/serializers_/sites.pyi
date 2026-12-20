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
from dcim.choices import *
_T = TypeVar('_T')

__all__ = ('LocationSerializer', 'RegionSerializer', 'SiteGroupSerializer', 'SiteSerializer')
class RegionSerializer(NestedGroupModelSerializer):
    parent: Any
    site_count: int
    prefix_count: Any
class SiteGroupSerializer(NestedGroupModelSerializer):
    parent: Any
    site_count: int
    prefix_count: Any
class SiteSerializer(PrimaryModelSerializer):
    status: Any
    region: Any
    group: Any
    tenant: Any
    time_zone: Any
    asns: Any
    circuit_count: Any
    device_count: Any
    prefix_count: Any
    rack_count: Any
    vlan_count: Any
    virtualmachine_count: Any
class LocationSerializer(NestedGroupModelSerializer):
    site: Any
    parent: Any
    status: Any
    tenant: Any
    rack_count: int
    device_count: int
    prefix_count: Any
