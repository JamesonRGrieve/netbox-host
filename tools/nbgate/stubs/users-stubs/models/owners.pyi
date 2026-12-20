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
from netbox.models import AdminModel
import netbox.models
import netbox.models.mixins
import users.models
import users.models.owners
_T = TypeVar('_T')

__all__ = ('Owner', 'OwnerGroup')
class OwnerGroup(AdminModel):
    name: str
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    members: RestrictedRelatedManager[users.models.owners.Owner]
class Owner(AdminModel):
    name: str
    group: users.models.OwnerGroup | None
    group_id: int | None
    user_groups: RestrictedManyToManyManager[users.models.Group]
    users: RestrictedManyToManyManager[users.models.User]
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    ownermixin_set: RestrictedRelatedManager[netbox.models.mixins.OwnerMixin]
