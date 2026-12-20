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
from django_tables2.columns.base import Column
_T = TypeVar('_T')

class CheckBoxColumn(Column):
    def __init__(self, attrs: Any = ..., checked: Any = ..., **extra: Any) -> None: ...
    @property
    def header(self) -> Any: ...
    def render(self, value: Any, bound_column: Any, record: Any) -> Any: ...
    def is_checked(self, value: Any, record: Any) -> Any: ...
