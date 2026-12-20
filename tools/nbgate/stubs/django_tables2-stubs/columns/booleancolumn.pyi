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

class BooleanColumn(Column):
    def __init__(self, null: Any = ..., yesno: Any = ..., **kwargs: Any) -> None: ...
    def _get_bool_value(self, record: Any, value: Any, bound_column: Any) -> Any: ...
    def render(self, value: Any, record: Any, bound_column: Any) -> Any: ...
    def value(self, record: Any, value: Any, bound_column: Any) -> Any: ...
    @classmethod
    def from_field(cls, field: Any, **kwargs: Any) -> Any: ...
