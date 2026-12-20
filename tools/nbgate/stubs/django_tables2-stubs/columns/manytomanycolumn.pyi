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

class ManyToManyColumn(Column):
    def __init__(self, transform: Any = ..., filter: Any = ..., separator: Any = ..., linkify_item: Any = ..., *args: Any, **kwargs: Any) -> None: ...
    def transform(self, obj: Any) -> Any: ...
    def filter(self, qs: Any) -> Any: ...
    def render(self, value: Any) -> Any: ...
    @classmethod
    def from_field(cls, field: Any, **kwargs: Any) -> Any: ...
