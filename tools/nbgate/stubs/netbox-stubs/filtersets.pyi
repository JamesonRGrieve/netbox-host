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
import django_filters
from users.filterset_mixins import OwnerFilterMixin
_T = TypeVar('_T')

__all__ = ('AttributeFiltersMixin', 'BaseFilterSet', 'ChangeLoggedModelFilterSet', 'NestedGroupModelFilterSet', 'NetBoxModelFilterSet', 'OrganizationalModelFilterSet', 'PrimaryModelFilterSet')
STANDARD_LOOKUPS: tuple[str, ...]
class BaseFilterSet(django_filters.FilterSet):
    FILTER_DEFAULTS: Any
    def __init__(self, data: Any = ..., *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def _get_filter_lookup_dict(existing_filter: Any) -> Any: ...
    @classmethod
    def get_additional_lookups(cls, existing_filter_name: Any, existing_filter: Any) -> Any: ...
    @classmethod
    def get_filters(cls) -> Any: ...
    @classmethod
    def filter_for_lookup(cls, field: Any, lookup_type: Any) -> Any: ...
class ChangeLoggedModelFilterSet(BaseFilterSet):
    created: Any
    last_updated: Any
    created_by_request: Any
    updated_by_request: Any
    modified_by_request: Any
    def filter_by_request(self, queryset: Any, name: Any, value: Any) -> Any: ...
class NetBoxModelFilterSet(ChangeLoggedModelFilterSet):
    q: Any
    tag: Any
    tag_id: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class PrimaryModelFilterSet(OwnerFilterMixin, NetBoxModelFilterSet):
    ...
class OrganizationalModelFilterSet(OwnerFilterMixin, NetBoxModelFilterSet):
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class NestedGroupModelFilterSet(OwnerFilterMixin, NetBoxModelFilterSet):
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class AttributeFiltersMixin:
    attributes_field_name: str
    attribute_filter_prefix: str
    def __init__(self, data: Any = ..., queryset: Any = ..., *, request: Any = ..., prefix: Any = ...) -> None: ...
    def _get_field_lookup(self, key: Any) -> Any: ...
    def filter_queryset(self, queryset: Any) -> Any: ...
