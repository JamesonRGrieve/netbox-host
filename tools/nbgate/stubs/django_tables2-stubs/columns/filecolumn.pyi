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
from django_tables2.columns.linkcolumn import BaseLinkColumn
_T = TypeVar('_T')

class FileColumn(BaseLinkColumn):
    def __init__(self, verify_exists: Any = ..., **kwargs: Any) -> None: ...
    def get_url(self, value: Any, record: Any) -> Any: ...
    def text_value(self, record: Any, value: Any) -> Any: ...
    def render(self, record: Any, value: Any) -> Any: ...
    @classmethod
    def from_field(cls, field: Any, **kwargs: Any) -> Any: ...
