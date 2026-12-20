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

class TemplateColumn(Column):
    empty_values: Any
    def __init__(self, template_code: Any = ..., template_name: Any = ..., extra_context: Any = ..., **extra: Any) -> None: ...
    def render(self, record: Any, table: Any, value: Any, bound_column: Any, **kwargs: Any) -> Any: ...
    def value(self, **kwargs: Any) -> Any: ...
