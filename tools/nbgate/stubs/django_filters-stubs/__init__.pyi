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
from django_filters.filterset import FilterSet as FilterSet
from django_filters.filterset import UnknownFieldBehavior as UnknownFieldBehavior
from django_filters.filters import *
_T = TypeVar('_T')

def parse_version(version: Any) -> Any: ...
VERSION: Any
