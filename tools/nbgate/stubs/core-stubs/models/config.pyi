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
_T = TypeVar('_T')

__all__ = ('ConfigRevision',)
class ConfigRevision(models.Model):
    active: bool
    created: datetime.datetime
    comment: str
    data: Any | None
    def __str__(self) -> str: ...
    def __getattr__(self, item: Any) -> Any: ...
    def get_absolute_url(self) -> str: ...
    def activate(self, update_db: Any = ...) -> None: ...
    @property
    def is_active(self) -> Any: ...
