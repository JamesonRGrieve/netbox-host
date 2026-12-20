import datetime
from collections.abc import Callable
from decimal import Decimal
from ipaddress import IPv4Address, IPv6Address
from typing import Any, TypeVar
from uuid import UUID

from drf_spectacular.types import OpenApiTypes
from rest_framework.fields import Field
from rest_framework.serializers import Serializer

_F = TypeVar("_F", bound=Callable[..., Any])

def extend_schema_field(
    field: Serializer
    | type[Serializer]
    | Field[Any, Any, Any, Any]
    | type[Field[Any, Any, Any, Any]]
    | OpenApiTypes
    | dict[str, Any]
    | type[str]
    | type[float]
    | type[bool]
    | type[bytes]
    | type[int]
    | type[dict[str, Any]]
    | type[UUID]
    | type[Decimal]
    | type[datetime.datetime]
    | type[datetime.date]
    | type[datetime.time]
    | type[datetime.timedelta]
    | type[IPv4Address]
    | type[IPv6Address],
    component_name: str | None = None,
) -> Callable[[_F], _F]: ...
