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
from core.events import *
_T = TypeVar('_T')

CUSTOMFIELD_EMPTY_VALUES: Any
IMAGE_ATTACHMENT_IMAGE_FORMATS: dict[str, Any]
DEFAULT_MIME_TYPE: str
HTTP_CONTENT_TYPE_JSON: str
WEBHOOK_EVENT_TYPES: dict[str, Any]
JINJA_ENV_PARAMS_ALLOWED: dict[str, Any]
DEFAULT_DASHBOARD: list[dict[str, Any]]
LOG_LEVEL_RANK: dict[str, Any]
