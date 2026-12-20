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
from django_tables2.columns import BoundColumns
from django_tables2.data import TableData
from django_tables2.rows import BoundRows
_T = TypeVar('_T')

class DeclarativeColumnsMetaclass(type):
    def __new__(mcs: Any, name: Any, bases: Any, attrs: Any) -> Any: ...
class TableOptions:
    def __init__(self, options: Any, class_name: Any) -> None: ...
    def _check_types(self, options: Any, class_name: Any) -> None: ...
class Table(metaclass=DeclarativeColumnsMetaclass):
    def __init__(self, data: Any = ..., order_by: Any = ..., orderable: Any = ..., empty_text: Any = ..., exclude: Any = ..., attrs: Any = ..., row_attrs: Any = ..., pinned_row_attrs: Any = ..., sequence: Any = ..., prefix: Any = ..., order_by_field: Any = ..., page_field: Any = ..., per_page_field: Any = ..., template_name: Any = ..., default: Any = ..., request: Any = ..., show_header: Any = ..., show_footer: Any = ..., extra_columns: Any = ...) -> None: ...
    def get_top_pinned_data(self) -> None: ...
    def get_bottom_pinned_data(self) -> None: ...
    def before_render(self, request: Any) -> None: ...
    def as_html(self, request: Any) -> Any: ...
    def as_values(self, exclude_columns: Any = ...) -> Any: ...
    def has_footer(self) -> Any: ...
    show_header: Any
    order_by: Any
    order_by_field: Any
    page_field: Any
    def paginate(self, paginator_class: Any = ..., per_page: Any = ..., page: Any = ..., *args: Any, **kwargs: Any) -> Any: ...
    per_page_field: Any
    prefix: Any
    prefixed_order_by_field: Any
    prefixed_page_field: Any
    prefixed_per_page_field: Any
    sequence: Any
    orderable: Any
    template_name: Any
    paginated_rows: Any
    def get_column_class_names(self, classes_set: Any, bound_column: Any) -> Any: ...
    columns: BoundColumns
    rows: BoundRows
    data: TableData
def table_factory(model: Any, table: Any = ..., fields: Any = ..., exclude: Any = ..., localize: Any = ...) -> Any: ...
