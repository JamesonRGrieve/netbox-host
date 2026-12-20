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
_T = TypeVar('_T')

__all__ = ('ContentTypeFilter', 'MultiValueArrayFilter', 'MultiValueBigNumberFilter', 'MultiValueCharFilter', 'MultiValueContentTypeFilter', 'MultiValueDateFilter', 'MultiValueDateTimeFilter', 'MultiValueDecimalFilter', 'MultiValueMACAddressFilter', 'MultiValueNumberFilter', 'MultiValueTimeFilter', 'MultiValueWWNFilter', 'NullableCharFieldFilter', 'NumericArrayFilter', 'TreeNodeMultipleChoiceFilter')
def multivalue_field_factory(field_class: Any) -> Any: ...
class MultiValueCharFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueDateFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueDateTimeFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueNumberFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueBigNumberFilter(MultiValueNumberFilter):
    field_class: Any
class MultiValueDecimalFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueTimeFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class MultiValueArrayFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
    def __init__(self, *args: Any, lookup_expr: Any = ..., **kwargs: Any) -> None: ...
    def get_filter_predicate(self, v: Any) -> Any: ...
class MultiValueMACAddressFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
    def filter(self, qs: Any, value: Any) -> Any: ...
class MultiValueWWNFilter(django_filters.MultipleChoiceFilter):
    field_class: Any
class TreeNodeMultipleChoiceFilter(django_filters.ModelMultipleChoiceFilter):
    def get_filter_predicate(self, v: Any) -> Any: ...
    def filter(self, qs: Any, value: Any) -> Any: ...
class NullableCharFieldFilter(django_filters.CharFilter):
    def filter(self, qs: Any, value: Any) -> Any: ...
class NumericArrayFilter(django_filters.NumberFilter):
    def filter(self, qs: Any, value: Any) -> Any: ...
class ContentTypeFilter(django_filters.CharFilter):
    def filter(self, qs: Any, value: Any) -> Any: ...
class MultiValueContentTypeFilter(MultiValueCharFilter):
    def filter(self, qs: Any, value: Any) -> Any: ...
