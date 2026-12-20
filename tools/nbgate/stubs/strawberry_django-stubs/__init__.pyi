import warnings
from typing import TYPE_CHECKING, Any

from . import auth, federation, filters, mutations, ordering, pagination, relay
from strawberry_django.fields.field import connection, node, offset_paginated
from strawberry_django.fields.filter_order import filter_field, order_field
from strawberry_django.fields.filter_types import (
    BaseFilterLookup,
    ComparisonFilterLookup,
    DateFilterLookup,
    DatetimeFilterLookup,
    FilterLookup,
    RangeLookup,
    StrFilterLookup,
    TimeFilterLookup,
)
from strawberry_django.fields.types import (
    DjangoFileType,
    DjangoImageType,
    DjangoModelType,
    ListInput,
    ManyToManyInput,
    ManyToOneInput,
    NodeInput,
    NodeInputPartial,
    OneToManyInput,
    OneToOneInput,
)
from strawberry_django.filters import filter_type, process_filters
from strawberry_django.mutations.mutations import input_mutation, mutation
from strawberry_django.ordering import Ordering, order, order_type, process_order
from strawberry_django.resolvers import django_resolver
from strawberry_django.type import input, interface, partial, type  # noqa: A004

if TYPE_CHECKING:
    from strawberry_django.filters import filter  # noqa: A004, F401

__all__ = [
    "BaseFilterLookup",
    "ComparisonFilterLookup",
    "DateFilterLookup",
    "DatetimeFilterLookup",
    "DjangoFileType",
    "DjangoImageType",
    "DjangoModelType",
    "FilterLookup",
    "ListInput",
    "ManyToManyInput",
    "ManyToOneInput",
    "NodeInput",
    "NodeInputPartial",
    "OneToManyInput",
    "OneToOneInput",
    "Ordering",
    "RangeLookup",
    "StrFilterLookup",
    "TimeFilterLookup",
    "auth",
    "connection",
    "django_resolver",
    "federation",
    "field",
    "filter_field",
    "filter_type",
    "filters",
    "input",
    "input_mutation",
    "interface",
    "mutation",
    "mutations",
    "node",
    "offset_paginated",
    "order",
    "order_field",
    "order_type",
    "ordering",
    "pagination",
    "partial",
    "process_filters",
    "process_order",
    "relay",
    "type",
]


def __getattr__(name: str) -> Any:
    if name == "filter":
        warnings.warn(
            "`filter` is deprecated, use `filter_type` instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        return filter_type
    raise AttributeError(f"module {__name__} has no attribute {name}")

import builtins
import dataclasses
from collections.abc import Callable, Mapping, Sequence
from typing import Any, Literal, TypeVar, overload

from strawberry.extensions.field_extension import FieldExtension
from strawberry.permission import BasePermission
from strawberry.types.field import _RESOLVER_TYPE
from strawberry.types.unset import UnsetType
from strawberry_django.fields.field import StrawberryDjangoField
from strawberry_django.utils.typing import AnnotateType, PrefetchType, TypeOrMapping, TypeOrSequence

_T = TypeVar("_T")

@overload
def field(
    *,
    field_cls: builtins.type[StrawberryDjangoField] = StrawberryDjangoField,
    resolver: _RESOLVER_TYPE[_T],
    name: str | None = None,
    field_name: str | None = None,
    is_subscription: bool = False,
    description: str | None = None,
    init: Literal[False] = False,
    permission_classes: list[builtins.type[BasePermission]] | None = None,
    deprecation_reason: str | None = None,
    default: Any = ...,
    default_factory: Callable[..., object] | object = ...,
    metadata: Mapping[Any, Any] | None = None,
    directives: Sequence[object] | None = ...,
    graphql_type: Any | None = None,
    extensions: Sequence[FieldExtension] = ...,
    pagination: bool | UnsetType = ...,
    filters: Any | builtins.type | UnsetType | None = ...,
    order: Any | builtins.type | UnsetType | None = ...,
    ordering: Any | builtins.type | UnsetType | None = ...,
    only: TypeOrSequence[str] | None = None,
    select_related: TypeOrSequence[str] | None = None,
    prefetch_related: TypeOrSequence[PrefetchType] | None = None,
    annotate: TypeOrMapping[AnnotateType] | None = None,
    disable_optimization: bool = False,
) -> _T: ...

@overload
def field(
    *,
    field_cls: builtins.type[StrawberryDjangoField] = StrawberryDjangoField,
    name: str | None = None,
    field_name: str | None = None,
    is_subscription: bool = False,
    description: str | None = None,
    init: Literal[True] = True,
    permission_classes: list[builtins.type[BasePermission]] | None = None,
    deprecation_reason: str | None = None,
    default: Any = ...,
    default_factory: Callable[..., object] | object = ...,
    metadata: Mapping[Any, Any] | None = None,
    directives: Sequence[object] | None = ...,
    graphql_type: Any | None = None,
    extensions: Sequence[FieldExtension] = ...,
    pagination: bool | UnsetType = ...,
    filters: Any | builtins.type | UnsetType | None = ...,
    order: Any | builtins.type | UnsetType | None = ...,
    ordering: Any | builtins.type | UnsetType | None = ...,
    only: TypeOrSequence[str] | None = None,
    select_related: TypeOrSequence[str] | None = None,
    prefetch_related: TypeOrSequence[PrefetchType] | None = None,
    annotate: TypeOrMapping[AnnotateType] | None = None,
    disable_optimization: bool = False,
) -> Any: ...

@overload
def field(
    resolver: _RESOLVER_TYPE[Any],
    *,
    field_cls: builtins.type[StrawberryDjangoField] = StrawberryDjangoField,
    name: str | None = None,
    field_name: str | None = None,
    is_subscription: bool = False,
    description: str | None = None,
    permission_classes: list[builtins.type[BasePermission]] | None = None,
    deprecation_reason: str | None = None,
    default: Any = ...,
    default_factory: Callable[..., object] | object = ...,
    metadata: Mapping[Any, Any] | None = None,
    directives: Sequence[object] | None = ...,
    graphql_type: Any | None = None,
    extensions: Sequence[FieldExtension] = ...,
    pagination: bool | UnsetType = ...,
    filters: Any | builtins.type | UnsetType | None = ...,
    order: Any | builtins.type | UnsetType | None = ...,
    ordering: Any | builtins.type | UnsetType | None = ...,
    only: TypeOrSequence[str] | None = None,
    select_related: TypeOrSequence[str] | None = None,
    prefetch_related: TypeOrSequence[PrefetchType] | None = None,
    annotate: TypeOrMapping[AnnotateType] | None = None,
    disable_optimization: bool = False,
) -> StrawberryDjangoField: ...
