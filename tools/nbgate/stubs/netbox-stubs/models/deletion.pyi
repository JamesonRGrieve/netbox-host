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
from django.db.models.deletion import Collector
_T = TypeVar('_T')

logger: Any
class CustomCollector(Collector):
    def collect(self, objs: Any, source: Any = ..., nullable: Any = ..., collect_related: Any = ..., source_attr: Any = ..., reverse_dependency: Any = ..., keep_parents: Any = ..., fail_on_restricted: Any = ...) -> None: ...
class DeleteMixin:
    @classmethod
    def verify_mro(cls, instance: Any) -> None: ...
