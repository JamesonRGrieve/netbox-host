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
from rest_framework import serializers
from netbox.api.serializers import PrimaryModelSerializer
from ipam.choices import *
_T = TypeVar('_T')

__all__ = ('AggregateSerializer', 'AvailableIPRequestSerializer', 'AvailableIPSerializer', 'AvailablePrefixSerializer', 'IPAddressSerializer', 'IPRangeSerializer', 'PrefixLengthSerializer', 'PrefixSerializer')
class AggregateSerializer(PrimaryModelSerializer):
    family: Any
    rir: Any
    tenant: Any
    prefix: netaddr.IPNetwork
class PrefixSerializer(PrimaryModelSerializer):
    family: Any
    vrf: Any
    scope_type: Any
    scope_id: int
    scope: Any
    tenant: Any
    vlan: Any
    status: Any
    role: Any
    children: int
    _depth: int
    prefix: netaddr.IPNetwork
class PrefixLengthSerializer(serializers.Serializer):
    prefix_length: int
    def to_internal_value(self, data: Any) -> Any: ...
class AvailablePrefixSerializer(serializers.Serializer):
    family: int
    prefix: str
    vrf: Any
    def to_representation(self, instance: Any) -> Any: ...
class IPRangeSerializer(PrimaryModelSerializer):
    family: Any
    start_address: netaddr.IPNetwork
    end_address: netaddr.IPNetwork
    vrf: Any
    tenant: Any
    status: Any
    role: Any
class AvailableIPRequestSerializer(serializers.Serializer):
    prefix_length: int
    def to_internal_value(self, data: Any) -> Any: ...
class IPAddressSerializer(PrimaryModelSerializer):
    family: Any
    address: netaddr.IPNetwork
    vrf: Any
    tenant: Any
    status: Any
    role: Any
    assigned_object_type: Any
    assigned_object: Any
    nat_inside: Any
    nat_outside: Any
class AvailableIPSerializer(serializers.Serializer):
    family: int
    address: str
    vrf: Any
    description: str
    def to_representation(self, instance: Any) -> Any: ...
