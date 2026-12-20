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
from django import forms
from utilities.forms.constants import *
_T = TypeVar('_T')

__all__ = ('ExpandableIPNetworkField', 'ExpandableNameField')
class ExpandableNameField(forms.CharField):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def to_python(self, value: Any) -> Any: ...
class ExpandableIPNetworkField(forms.CharField):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def to_python(self, value: Any) -> Any: ...
def __getattr__(name: Any) -> Any: ...
