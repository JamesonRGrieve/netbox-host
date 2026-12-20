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

__all__ = ('FieldSet', 'InlineFields', 'M2MAddRemoveFields', 'ObjectAttribute', 'TabbedGroups')
class FieldSet:
    def __init__(self, *items: Any, name: Any = ...) -> None: ...
class InlineFields:
    def __init__(self, *fields: Any, label: Any = ...) -> None: ...
class TabbedGroups:
    def __init__(self, *fieldsets: Any) -> None: ...
    @property
    def tabs(self) -> Any: ...
class M2MAddRemoveFields:
    THRESHOLD: int
    def __init__(self, name: Any) -> None: ...
class ObjectAttribute:
    def __init__(self, name: Any) -> None: ...
