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
import django_tables2 as tables
from netbox.tables import columns
from utilities.html import highlight
from extras.choices import *
from netbox.tables.template_code import *
_T = TypeVar('_T')

__all__ = ('BaseTable', 'NestedGroupModelTable', 'NetBoxTable', 'OrganizationalModelTable', 'PrimaryModelTable', 'SearchTable')
class BaseTable(tables.Table):
    exempt_columns: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _get_columns(self, visible: Any = ...) -> Any: ...
    @property
    def available_columns(self) -> Any: ...
    @property
    def selected_columns(self) -> Any: ...
    @property
    def objects_count(self) -> Any: ...
    def _set_columns(self, selected_columns: Any) -> None: ...
    def _apply_prefetching(self, columns: Any = ...) -> None: ...
    def configure(self, request: Any) -> None: ...
    @property
    def configuration(self) -> Any: ...
    @property
    def config_params(self) -> Any: ...
    class Meta: ...
    name: Any
class NetBoxTable(BaseTable):
    pk: Any
    id: Any
    actions: Any
    exempt_columns: tuple[str, ...]
    embedded: bool
    def __init__(self, *args: Any, extra_columns: Any = ..., **kwargs: Any) -> None: ...
    @property
    def htmx_url(self) -> Any: ...
    class Meta(BaseTable.Meta): ...
class PrimaryModelTable(NetBoxTable):
    owner_group: Any
    owner: Any
    comments: Any
class OrganizationalModelTable(NetBoxTable):
    owner_group: Any
    owner: Any
    comments: Any
class NestedGroupModelTable(NetBoxTable):
    owner_group: Any
    owner: Any
    name: Any
    parent: Any
    comments: Any
class SearchTable(tables.Table):
    object_type: Any
    object: Any
    field: Any
    value: Any
    attrs: Any
    trim_length: int
    def __init__(self, data: Any, highlight: Any = ..., **kwargs: Any) -> None: ...
    def render_field(self, value: Any, record: Any) -> Any: ...
    def render_value(self, value: Any) -> Any: ...
