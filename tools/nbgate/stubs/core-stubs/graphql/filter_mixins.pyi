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
from datetime import datetime
from typing import Annotated
import strawberry
from strawberry_django import DatetimeFilterLookup
_T = TypeVar('_T')

__all__ = ('ChangeLoggingMixin',)
class ChangeLoggingMixin:
    changelog: Annotated['ObjectChangeFilter', strawberry.lazy('core.graphql.filters')] | None
    created: DatetimeFilterLookup[datetime] | None
    last_updated: DatetimeFilterLookup[datetime] | None
