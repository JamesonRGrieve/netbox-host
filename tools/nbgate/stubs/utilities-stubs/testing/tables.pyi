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
from utilities.testing.base import TestCase
_T = TypeVar('_T')

__all__ = ('ModelTableTestCase', 'TableTestCases')
class ModelTableTestCase(TestCase):
    table: ClassVar[Any]
    excluded_orderable_columns: ClassVar[Any]
    queryset_sources: ClassVar[Any]
    queryset_source_view_classes: ClassVar[Any]
    @classmethod
    def validate_table_test_case(cls) -> None: ...
    def get_request(self) -> Any: ...
    def get_table(self, queryset: Any) -> Any: ...
    @classmethod
    def is_queryset_source_view(cls, view: Any) -> Any: ...
    @classmethod
    def get_queryset_sources(cls) -> Any: ...
    def iter_orderable_columns(self, queryset: Any) -> Any: ...
class TableTestCases:
    class StandardTableTestCase(ModelTableTestCase):
        @classmethod
        def setUpClass(cls) -> None: ...
        def test_every_orderable_column_renders(self) -> None: ...
