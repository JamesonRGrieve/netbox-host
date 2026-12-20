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

__all__ = ('ButtonColorChoices', 'CSVDelimiterChoices', 'ColorChoices', 'DistanceUnitChoices', 'ImportFormatChoices', 'ImportMethodChoices', 'WeightUnitChoices')
class ColorChoices(ChoiceSet):
    COLOR_DARK_RED: str
    COLOR_RED: str
    COLOR_PINK: str
    COLOR_ROSE: str
    COLOR_FUCHSIA: str
    COLOR_PURPLE: str
    COLOR_DARK_PURPLE: str
    COLOR_INDIGO: str
    COLOR_BLUE: str
    COLOR_LIGHT_BLUE: str
    COLOR_CYAN: str
    COLOR_TEAL: str
    COLOR_AQUA: str
    COLOR_DARK_GREEN: str
    COLOR_GREEN: str
    COLOR_LIGHT_GREEN: str
    COLOR_LIME: str
    COLOR_YELLOW: str
    COLOR_AMBER: str
    COLOR_ORANGE: str
    COLOR_DARK_ORANGE: str
    COLOR_BROWN: str
    COLOR_LIGHT_GREY: str
    COLOR_GREY: str
    COLOR_DARK_GREY: str
    COLOR_BLACK: str
    COLOR_WHITE: str
    CHOICES: Any
class ButtonColorChoices(ChoiceSet):
    DEFAULT: str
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
    GREY: str
    BLACK: str
    WHITE: str
    CHOICES: Any
class ImportMethodChoices(ChoiceSet):
    DIRECT: str
    UPLOAD: str
    DATA_FILE: str
    CHOICES: Any
class ImportFormatChoices(ChoiceSet):
    AUTO: str
    CSV: str
    JSON: str
    YAML: str
    CHOICES: Any
class CSVDelimiterChoices(ChoiceSet):
    AUTO: str
    COMMA: Any
    SEMICOLON: Any
    PIPE: Any
    TAB: Any
    CHOICES: Any
class DistanceUnitChoices(ChoiceSet):
    UNIT_KILOMETER: str
    UNIT_METER: str
    UNIT_MILE: str
    UNIT_FOOT: str
    CHOICES: Any
class WeightUnitChoices(ChoiceSet):
    UNIT_KILOGRAM: str
    UNIT_GRAM: str
    UNIT_POUND: str
    UNIT_OUNCE: str
    CHOICES: Any
