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
from dcim.choices import *
_T = TypeVar('_T')

__all__ = ('RackUnitSerializer',)
class RackUnitSerializer(serializers.Serializer):
    id: decimal.Decimal
    name: str
    face: Any
    device: Any
    occupied: bool
    display: Any
    description: Any
    def get_display(self, obj: Any) -> Any: ...
    def get_description(self, obj: Any) -> Any: ...
