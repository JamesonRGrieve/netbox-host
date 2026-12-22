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

__all__ = ('BaseFilterSetTests', 'ChangeLoggedFilterSetTests', 'BaseFilterSetTestMixin', 'ChangeLoggedFilterSetTestMixin')
EXEMPT_MODEL_FIELDS: tuple[str, ...]
class BaseFilterSetTests:
    queryset: ClassVar[Any]
    filterset: ClassVar[Any]
    ignore_fields: ClassVar[Any]
    filter_name_map: ClassVar[Any]
    def get_m2m_filter_name(self, field: Any) -> Any: ...
    def get_filters_for_model_field(self, field: Any) -> Any: ...
    def test_id(self) -> None: ...
    def test_missing_filters(self) -> None: ...
class ChangeLoggedFilterSetTests(BaseFilterSetTests):
    def test_created(self) -> None: ...
    def test_last_updated(self) -> None: ...
# NetBox 4.7 names (the 4.6 ones are gone there); plugins import whichever the running NetBox has.
BaseFilterSetTestMixin = BaseFilterSetTests
ChangeLoggedFilterSetTestMixin = ChangeLoggedFilterSetTests
