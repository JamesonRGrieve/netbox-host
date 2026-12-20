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
from netbox.api.serializers import BaseModelSerializer
from netbox.api.serializers import NetBoxModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
from dcim.choices import *
_T = TypeVar('_T')

__all__ = ('CableBundleSerializer', 'CablePathSerializer', 'CableSerializer', 'CableTerminationSerializer', 'CabledObjectSerializer', 'TracedCableSerializer')
class CableBundleSerializer(PrimaryModelSerializer):
    cable_count: int
class CableSerializer(PrimaryModelSerializer):
    a_terminations: Any
    b_terminations: Any
    status: Any
    profile: Any
    tenant: Any
    length_unit: Any
    bundle: Any
class TracedCableSerializer(BaseModelSerializer):
    ...
class CableTerminationSerializer(NetBoxModelSerializer):
    termination_type: Any
    termination: Any
class CablePathSerializer(serializers.ModelSerializer):
    path: Any
    def get_path(self, obj: Any) -> Any: ...
class CabledObjectSerializer(serializers.ModelSerializer):
    cable: Any
    cable_end: Any
    link_peers_type: Any
    link_peers: Any
    _occupied: Any
    def get_link_peers_type(self, obj: Any) -> Any: ...
    def get_link_peers(self, obj: Any) -> Any: ...
    def get__occupied(self, obj: Any) -> Any: ...
