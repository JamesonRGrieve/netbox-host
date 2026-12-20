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
import django_filters
_T = TypeVar('_T')

__all__ = ('OwnerFilterMixin',)
class OwnerFilterMixin(django_filters.FilterSet):
    owner_group_id: Any
    owner_group: Any
    owner_id: Any
    owner: Any
