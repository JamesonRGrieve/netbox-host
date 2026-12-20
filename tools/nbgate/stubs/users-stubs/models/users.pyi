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
from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import GroupManager as DjangoGroupManager
from django.contrib.auth.models import Permission
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.models import UserManager as DjangoUserManager
import extras.models
import extras.models.dashboard
import extras.models.notifications
import users.models
import users.models.owners
import users.models.preferences
import users.models.tokens
import users.models.users
_T = TypeVar('_T')

__all__ = ('Group', 'GroupManager', 'User', 'UserManager')
class GroupManager(DjangoGroupManager[Group]):
    ...
class Group(models.Model):
    name: str
    description: str
    object_permissions: RestrictedManyToManyManager[users.models.ObjectPermission]
    permissions: RestrictedManyToManyManager[Permission]
    objects: ClassVar[GroupManager]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def natural_key(self) -> Any: ...
    notification_groups: RestrictedRelatedManager[extras.models.notifications.NotificationGroup]
    owners: RestrictedRelatedManager[users.models.owners.Owner]
    users: RestrictedRelatedManager[users.models.users.User]
class UserManager(DjangoUserManager[User]):
    def create_user(self, username: Any, email: Any = ..., password: Any = ..., **extra_fields: Any) -> Any: ...
    async def acreate_user(self, username: Any, email: Any = ..., password: Any = ..., **extra_fields: Any) -> Any: ...
    def create_superuser(self, username: Any, email: Any = ..., password: Any = ..., **extra_fields: Any) -> Any: ...
    async def acreate_superuser(self, username: Any, email: Any = ..., password: Any = ..., **extra_fields: Any) -> Any: ...
class User(AbstractBaseUser, PermissionsMixin):
    username: str
    first_name: str
    last_name: str
    email: str
    is_active: bool
    date_joined: datetime.datetime
    groups: RestrictedManyToManyManager[users.models.Group]
    object_permissions: RestrictedManyToManyManager[users.models.ObjectPermission]
    objects: ClassVar[UserManager]
    EMAIL_FIELD: str
    USERNAME_FIELD: str
    REQUIRED_FIELDS: list[str]
    def get_absolute_url(self) -> str: ...
    def get_full_name(self) -> Any: ...
    def get_short_name(self) -> Any: ...
    def email_user(self, subject: Any, message: Any, from_email: Any = ..., **kwargs: Any) -> None: ...
    dashboard: extras.models.dashboard.Dashboard
    notification_groups: RestrictedRelatedManager[extras.models.notifications.NotificationGroup]
    owners: RestrictedRelatedManager[users.models.owners.Owner]
    config: users.models.preferences.UserConfig
    tokens: RestrictedRelatedManager[users.models.tokens.Token]
