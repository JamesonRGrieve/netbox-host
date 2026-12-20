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
from django.conf import settings
from netbox.models import ChangeLoggedModel
from users.models import User
import django.contrib.contenttypes.models
import extras.models
import users.models
_T = TypeVar('_T')

__all__ = ('Notification', 'NotificationGroup', 'Subscription')
def get_event_type_choices() -> Any: ...
class Notification(models.Model):
    created: datetime.datetime
    read: datetime.datetime | None
    user: settings.AUTH_USER_MODEL
    user_id: int
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    object_repr: str
    event_type: str
    def get_event_type_display(self) -> str: ...
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def event(self) -> Any: ...
    @classmethod
    def get_object_repr(cls, obj: Any) -> Any: ...
class NotificationGroup(ChangeLoggedModel):
    name: str
    description: str
    groups: RestrictedManyToManyManager[users.models.Group]
    users: RestrictedManyToManyManager[users.models.User]
    event_rules: RestrictedRelatedManager[extras.models.EventRule]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def members(self) -> Any: ...
    def notify(self, object_type: Any, object_id: Any, **kwargs: Any) -> None: ...
class Subscription(models.Model):
    created: datetime.datetime
    user: settings.AUTH_USER_MODEL
    user_id: int
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
