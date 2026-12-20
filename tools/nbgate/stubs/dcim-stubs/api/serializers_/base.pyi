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
_T = TypeVar('_T')

__all__ = ('ConnectedEndpointsSerializer', 'PortSerializer')
class ConnectedEndpointsSerializer(serializers.ModelSerializer):
    connected_endpoints_type: Any
    connected_endpoints: Any
    connected_endpoints_reachable: Any
    def get_connected_endpoints_type(self, obj: Any) -> Any: ...
    def get_connected_endpoints(self, obj: Any) -> Any: ...
    def get_connected_endpoints_reachable(self, obj: Any) -> Any: ...
class PortSerializer(serializers.ModelSerializer):
    @property
    def _mapper(self) -> Any: ...
    def create(self, validated_data: Any) -> Any: ...
    def update(self, instance: Any, validated_data: Any) -> Any: ...
