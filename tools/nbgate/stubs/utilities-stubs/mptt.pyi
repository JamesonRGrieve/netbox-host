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
from django.db.models import Manager
from mptt.querysets import TreeQuerySet as TreeQuerySet_
from utilities.querysets import RestrictedQuerySet
_T = TypeVar('_T')

__all__ = ('TreeManager', 'TreeQuerySet')
class TreeQuerySet(TreeQuerySet_, RestrictedQuerySet):
    ...
class TreeManager(models.Manager[Any, Any]):
    ...
