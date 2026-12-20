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

class ClusterStatusChoices(ChoiceSet):
    key: str
    STATUS_PLANNED: str
    STATUS_STAGING: str
    STATUS_ACTIVE: str
    STATUS_DECOMMISSIONING: str
    STATUS_OFFLINE: str
    CHOICES: Any
class VirtualMachineStatusChoices(ChoiceSet):
    key: str
    STATUS_OFFLINE: str
    STATUS_ACTIVE: str
    STATUS_PLANNED: str
    STATUS_STAGED: str
    STATUS_FAILED: str
    STATUS_DECOMMISSIONING: str
    STATUS_PAUSED: str
    CHOICES: Any
class VirtualMachineStartOnBootChoices(ChoiceSet):
    key: str
    STATUS_ON: str
    STATUS_OFF: str
    STATUS_LAST_STATE: str
    CHOICES: Any
