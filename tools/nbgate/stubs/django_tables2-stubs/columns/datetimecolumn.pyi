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
from django_tables2.columns.templatecolumn import TemplateColumn
_T = TypeVar('_T')

class DateTimeColumn(TemplateColumn):
    def __init__(self, format: Any = ..., short: Any = ..., *args: Any, **kwargs: Any) -> None: ...
    @classmethod
    def from_field(cls, field: Any, **kwargs: Any) -> Any: ...
