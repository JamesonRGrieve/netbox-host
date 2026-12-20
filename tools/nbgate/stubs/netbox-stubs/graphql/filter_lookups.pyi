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
from enum import Enum
from typing import Generic
from strawberry import ID
from strawberry_django import ComparisonFilterLookup
from strawberry_django import DateFilterLookup
from strawberry_django import DatetimeFilterLookup
from strawberry_django import FilterLookup
from strawberry_django import RangeLookup
from strawberry_django import StrFilterLookup
from strawberry_django import TimeFilterLookup
from netbox.graphql.scalars import BigInt
_T = TypeVar('_T')

__all__ = ('ArrayLookup', 'BigIntegerLookup', 'FloatArrayLookup', 'FloatLookup', 'IntegerArrayLookup', 'IntegerLookup', 'IntegerRangeArrayLookup', 'JSONFilter', 'StringArrayLookup', 'TreeNodeFilter')
T: Any
SKIP_MSG: str
class JSONLookup:
    string_lookup: StrFilterLookup[str] | None
    int_range_lookup: RangeLookup[int] | None
    int_comparison_lookup: ComparisonFilterLookup[int] | None
    float_range_lookup: RangeLookup[float] | None
    float_comparison_lookup: ComparisonFilterLookup[float] | None
    date_lookup: DateFilterLookup[str] | None
    datetime_lookup: DatetimeFilterLookup[str] | None
    time_lookup: TimeFilterLookup[str] | None
    boolean_lookup: FilterLookup[bool] | None
    def get_filter(self) -> Any: ...
class IntegerLookup:
    filter_lookup: FilterLookup[int] | None
    range_lookup: RangeLookup[int] | None
    comparison_lookup: ComparisonFilterLookup[int] | None
    def get_filter(self) -> Any: ...
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
class BigIntegerLookup:
    filter_lookup: FilterLookup[BigInt] | None
    range_lookup: RangeLookup[BigInt] | None
    comparison_lookup: ComparisonFilterLookup[BigInt] | None
    def get_filter(self) -> Any: ...
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
class FloatLookup:
    filter_lookup: FilterLookup[float] | None
    range_lookup: RangeLookup[float] | None
    comparison_lookup: ComparisonFilterLookup[float] | None
    def get_filter(self) -> Any: ...
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
class JSONFilter:
    path: str
    lookup: JSONLookup
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
class TreeNodeMatch(Enum):
    EXACT: str
    DESCENDANTS: str
    SELF_AND_DESCENDANTS: str
    CHILDREN: str
    SIBLINGS: str
    ANCESTORS: str
    PARENT: str
class TreeNodeFilter:
    id: ID
    match_type: TreeNodeMatch
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
def generate_tree_node_q_filter(model_class: Any, filter_value: Any) -> Any: ...
class ArrayLookup(Generic[T]):
    contains: list[T] | None
    contained_by: list[T] | None
    overlap: list[T] | None
    length: int | None
class IntegerArrayLookup(ArrayLookup[int]):
    ...
class FloatArrayLookup(ArrayLookup[float]):
    ...
class StringArrayLookup(ArrayLookup[str]):
    ...
class RangeArrayValueLookup(Generic[T]):
    contains: T | None
    def filter(self, info: Any, queryset: Any, prefix: Any = ...) -> Any: ...
class IntegerRangeArrayLookup(RangeArrayValueLookup[int]):
    ...
