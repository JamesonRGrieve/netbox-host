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

class BaseLinkColumn(Column):
    def __init__(self, text: Any = ..., *args: Any, **kwargs: Any) -> None: ...
    def text_value(self, record: Any, value: Any) -> Any: ...
    def value(self, record: Any, value: Any) -> Any: ...
    def render(self, record: Any, value: Any) -> Any: ...
class LinkColumn(BaseLinkColumn):
    def __init__(self, viewname: Any = ..., urlconf: Any = ..., args: Any = ..., kwargs: Any = ..., current_app: Any = ..., attrs: Any = ..., **extra: Any) -> None: ...
class RelatedLinkColumn(LinkColumn):
    ...
