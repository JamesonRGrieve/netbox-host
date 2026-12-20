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
from netbox.choices import ButtonColorChoices
from utilities.choices import ChoiceSet
_T = TypeVar('_T')

class CustomFieldTypeChoices(ChoiceSet):
    TYPE_TEXT: str
    TYPE_LONGTEXT: str
    TYPE_INTEGER: str
    TYPE_DECIMAL: str
    TYPE_BOOLEAN: str
    TYPE_DATE: str
    TYPE_DATETIME: str
    TYPE_URL: str
    TYPE_JSON: str
    TYPE_SELECT: str
    TYPE_MULTISELECT: str
    TYPE_OBJECT: str
    TYPE_MULTIOBJECT: str
    CHOICES: Any
class CustomFieldFilterLogicChoices(ChoiceSet):
    FILTER_DISABLED: str
    FILTER_LOOSE: str
    FILTER_EXACT: str
    CHOICES: Any
class CustomFieldUIVisibleChoices(ChoiceSet):
    ALWAYS: str
    IF_SET: str
    HIDDEN: str
    CHOICES: Any
class CustomFieldUIEditableChoices(ChoiceSet):
    YES: str
    NO: str
    HIDDEN: str
    CHOICES: Any
class CustomFieldChoiceSetBaseChoices(ChoiceSet):
    IATA: str
    ISO_3166: str
    UN_LOCODE: str
    CHOICES: Any
class CustomFieldChoiceColorChoices(ChoiceSet):
    BLUE: str
    INDIGO: str
    PURPLE: str
    PINK: str
    RED: str
    ORANGE: str
    YELLOW: str
    GREEN: str
    TEAL: str
    CYAN: str
    GRAY: str
    BLACK: str
    WHITE: str
    CHOICES: Any
class CustomLinkButtonClassChoices(ButtonColorChoices):
    LINK: str
    CHOICES: Any
class BookmarkOrderingChoices(ChoiceSet):
    ORDERING_NEWEST: str
    ORDERING_OLDEST: str
    ORDERING_ALPHABETICAL_AZ: str
    ORDERING_ALPHABETICAL_ZA: str
    CHOICES: Any
class JournalEntryKindChoices(ChoiceSet):
    key: str
    KIND_INFO: str
    KIND_SUCCESS: str
    KIND_WARNING: str
    KIND_DANGER: str
    CHOICES: Any
class LogLevelChoices(ChoiceSet):
    LOG_DEBUG: str
    LOG_INFO: str
    LOG_SUCCESS: str
    LOG_WARNING: str
    LOG_FAILURE: str
    CHOICES: Any
    SYSTEM_LEVELS: dict[str, Any]
class WebhookHttpMethodChoices(ChoiceSet):
    METHOD_GET: str
    METHOD_POST: str
    METHOD_PUT: str
    METHOD_PATCH: str
    METHOD_DELETE: str
    CHOICES: Any
class DashboardWidgetColorChoices(ChoiceSet):
    BLUE: str
    INDIGO: str
    PURPLE: str
    PINK: str
    RED: str
    ORANGE: str
    YELLOW: str
    GREEN: str
    TEAL: str
    CYAN: str
    GRAY: str
    BLACK: str
    WHITE: str
    CHOICES: Any
class EventRuleActionChoices(ChoiceSet):
    WEBHOOK: str
    SCRIPT: str
    NOTIFICATION: str
    CHOICES: Any
