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
from taggit.managers import _TaggableManager
_T = TypeVar('_T')

__all__ = ('NetBoxTaggableManager',)
class NetBoxTaggableManager(_TaggableManager):
    def add(self, *tags: Any, through_defaults: Any = ..., tag_kwargs: Any = ..., **kwargs: Any) -> None: ...
