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

__all__ = ('ActionsMixin', 'TableMixin')
LEGACY_ACTIONS: dict[str, Any]
class ActionsMixin:
    actions: Any
    def _convert_legacy_actions(self) -> None: ...
    def get_permitted_actions(self, user: Any, model: Any = ...) -> Any: ...
class TableMixin:
    def get_table(self, data: Any, request: Any, bulk_actions: Any = ...) -> Any: ...
