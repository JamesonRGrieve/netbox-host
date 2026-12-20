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
_T = TypeVar('_T')

NUMERIC_EXPANSION_PATTERN: str
ALPHANUMERIC_EXPANSION_PATTERN: str
IP4_EXPANSION_PATTERN: str
IP6_EXPANSION_PATTERN: str
BOOLEAN_WITH_BLANK_CHOICES: tuple[tuple[str, str], ...]
