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
from netbox.api.serializers.base import BaseModelSerializer
_T = TypeVar('_T')

__all__ = ('NestedTagSerializer', 'WritableNestedSerializer')
class WritableNestedSerializer(BaseModelSerializer):
    def to_internal_value(self, data: Any) -> Any: ...
class NestedTagSerializer(WritableNestedSerializer):
    ...
