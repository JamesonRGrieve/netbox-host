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
import uuid
from django.conf import settings
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('Job',)
class Job(models.Model):
    object_type: django.contrib.contenttypes.models.ContentType | None
    object_type_id: int | None
    object_id: int | None
    object: Any
    object_id: int
    name: str
    created: datetime.datetime
    scheduled: datetime.datetime | None
    interval: int | None
    started: datetime.datetime | None
    completed: datetime.datetime | None
    user: settings.AUTH_USER_MODEL | None
    user_id: int | None
    status: str
    def get_status_display(self) -> str: ...
    data: Any | None
    error: str
    job_id: uuid.UUID
    queue_name: str
    notifications: str
    def get_notifications_display(self) -> str: ...
    log_entries: list[Any]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def get_status_color(self) -> Any: ...
    def get_event_type(self) -> Any: ...
    @property
    def duration(self) -> Any: ...
    def start(self) -> None: ...
    def terminate(self, status: Any = ..., error: Any = ...) -> None: ...
    def log(self, record: Any) -> None: ...
    @classmethod
    def enqueue(cls, func: Any, instance: Any = ..., name: Any = ..., user: Any = ..., schedule_at: Any = ..., interval: Any = ..., immediate: Any = ..., queue_name: Any = ..., notifications: Any = ..., **kwargs: Any) -> Any: ...
