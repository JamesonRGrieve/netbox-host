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
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('ObjectChange',)
class ObjectChange(models.Model):
    time: datetime.datetime
    user: settings.AUTH_USER_MODEL | None
    user_id: int | None
    user_name: str
    request_id: uuid.UUID
    action: str
    def get_action_display(self) -> str: ...
    changed_object_type: django.contrib.contenttypes.models.ContentType
    changed_object_type_id: int
    changed_object_id: int
    changed_object: Any
    changed_object_id: int
    related_object_type: django.contrib.contenttypes.models.ContentType | None
    related_object_type_id: int | None
    related_object_id: int | None
    related_object: Any
    related_object_id: int
    object_repr: str
    message: str
    prechange_data: Any | None
    postchange_data: Any | None
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def get_action_color(self) -> Any: ...
    @property
    def has_changes(self) -> Any: ...
    @property
    def diff_exclude_fields(self) -> Any: ...
    def get_clean_data(self, prefix: Any) -> Any: ...
    @property
    def prechange_data_clean(self) -> Any: ...
    @property
    def postchange_data_clean(self) -> Any: ...
    def diff(self) -> Any: ...
