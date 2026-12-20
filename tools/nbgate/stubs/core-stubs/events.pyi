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

__all__ = ('JOB_COMPLETED', 'JOB_ERRORED', 'JOB_FAILED', 'JOB_STARTED', 'OBJECT_CREATED', 'OBJECT_DELETED', 'OBJECT_UPDATED')
OBJECT_CREATED: str
OBJECT_UPDATED: str
OBJECT_DELETED: str
JOB_STARTED: str
JOB_COMPLETED: str
JOB_FAILED: str
JOB_ERRORED: str
