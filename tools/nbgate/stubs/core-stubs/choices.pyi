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
from utilities.choices import ChoiceSet
_T = TypeVar('_T')

class DataSourceStatusChoices(ChoiceSet):
    NEW: str
    QUEUED: str
    SYNCING: str
    COMPLETED: str
    FAILED: str
    CHOICES: Any
class ManagedFileRootPathChoices(ChoiceSet):
    SCRIPTS: str
    REPORTS: str
    CHOICES: Any
class JobStatusChoices(ChoiceSet):
    STATUS_PENDING: str
    STATUS_SCHEDULED: str
    STATUS_RUNNING: str
    STATUS_COMPLETED: str
    STATUS_ERRORED: str
    STATUS_FAILED: str
    CHOICES: Any
    ENQUEUED_STATE_CHOICES: Any
    TERMINAL_STATE_CHOICES: Any
class JobNotificationChoices(ChoiceSet):
    NOTIFICATION_ALWAYS: str
    NOTIFICATION_ON_FAILURE: str
    NOTIFICATION_NEVER: str
    CHOICES: Any
class JobIntervalChoices(ChoiceSet):
    INTERVAL_MINUTELY: int
    INTERVAL_HOURLY: int
    INTERVAL_DAILY: Any
    INTERVAL_WEEKLY: Any
    CHOICES: Any
class ObjectChangeActionChoices(ChoiceSet):
    ACTION_CREATE: str
    ACTION_UPDATE: str
    ACTION_DELETE: str
    CHOICES: Any
