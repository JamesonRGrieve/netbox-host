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

__all__ = ('Dashboard',)
class Dashboard(models.Model):
    user: users.models.User
    user_id: int
    layout: list[Any]
    config: dict[str, Any]
    def get_widget(self, id: Any) -> Any: ...
    def get_layout(self) -> Any: ...
    def add_widget(self, widget: Any, x: Any = ..., y: Any = ...) -> None: ...
    def delete_widget(self, id: Any) -> None: ...
