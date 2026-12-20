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
import users.models
_T = TypeVar('_T')

__all__ = ('UserConfig',)
class UserConfig(models.Model):
    user: users.models.User
    user_id: int
    data: dict[str, Any]
    _netbox_private: bool
    def get(self, path: Any, default: Any = ...) -> Any: ...
    def all(self) -> Any: ...
    def set(self, path: Any, value: Any, commit: Any = ...) -> None: ...
    def clear(self, path: Any, commit: Any = ...) -> None: ...
