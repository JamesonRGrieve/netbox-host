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
from netbox.models.features import CloningMixin
import django.contrib.contenttypes.models
import users.models
import users.models.users
_T = TypeVar('_T')

__all__ = ('ObjectPermission',)
class ObjectPermission(CloningMixin, models.Model):
    name: str
    description: str
    enabled: bool
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    actions: list[str]
    constraints: Any | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def can_view(self) -> Any: ...
    @property
    def can_add(self) -> Any: ...
    @property
    def can_change(self) -> Any: ...
    @property
    def can_delete(self) -> Any: ...
    def list_constraints(self) -> Any: ...
    def get_registered_actions(self) -> Any: ...
    def get_additional_actions(self) -> Any: ...
    def get_absolute_url(self) -> str: ...
    groups: RestrictedRelatedManager[users.models.users.Group]
    users: RestrictedRelatedManager[users.models.users.User]
