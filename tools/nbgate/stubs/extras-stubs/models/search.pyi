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
import uuid
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('CachedValue',)
class CachedValue(models.Model):
    id: uuid.UUID
    timestamp: datetime.datetime
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    field: str
    type: str
    value: Any
    weight: int
    _netbox_private: bool
    def __str__(self) -> str: ...
    @property
    def display_attrs(self) -> Any: ...
