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

ObjectFieldValue: Any
class FieldTypes:
    FLOAT: str
    INTEGER: str
    STRING: str
    INET: str
    CIDR: str
class LookupTypes:
    PARTIAL: str
    EXACT: str
    STARTSWITH: str
    ENDSWITH: str
    REGEX: str
class SearchIndex:
    model: Any
    category: Any
    fields: Any
    display_attrs: Any
    @staticmethod
    def get_field_type(instance: Any, field_name: Any) -> Any: ...
    @staticmethod
    def get_attr_type(instance: Any, field_name: Any) -> Any: ...
    @staticmethod
    def get_field_value(instance: Any, field_name: Any) -> Any: ...
    @classmethod
    def get_category(cls) -> Any: ...
    @classmethod
    def to_cache(cls, instance: Any, custom_fields: Any = ...) -> Any: ...
def get_indexer(model: Any) -> Any: ...
def register_search(cls: type[_T]) -> type[_T]: ...
