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
_T = TypeVar('_T')

__all__ = ('CSVChoiceField', 'CSVContentTypeField', 'CSVModelChoiceField', 'CSVModelMultipleChoiceField', 'CSVMultipleChoiceField', 'CSVMultipleContentTypeField', 'CSVTypedChoiceField')
class CSVSelectWidget(forms.Select):
    def value_omitted_from_data(self, data: Any, files: Any, name: Any) -> Any: ...
class CSVChoicesMixin:
    STATIC_CHOICES: bool
    def __init__(self, *, choices: Any = ..., **kwargs: Any) -> None: ...
class CSVChoiceField(CSVChoicesMixin, forms.ChoiceField):
    widget: Any
class CSVMultipleChoiceField(CSVChoicesMixin, forms.MultipleChoiceField):
    def to_python(self, value: Any) -> Any: ...
class CSVTypedChoiceField(forms.TypedChoiceField):
    STATIC_CHOICES: bool
    widget: Any
class CSVModelChoiceField(forms.ModelChoiceField):
    default_error_messages: dict[str, Any]
    def to_python(self, value: Any) -> Any: ...
class CSVModelMultipleChoiceField(forms.ModelMultipleChoiceField):
    default_error_messages: dict[str, Any]
class CSVContentTypeField(CSVModelChoiceField):
    STATIC_CHOICES: bool
    def prepare_value(self, value: Any) -> Any: ...
    def to_python(self, value: Any) -> Any: ...
class CSVMultipleContentTypeField(forms.ModelMultipleChoiceField):
    STATIC_CHOICES: bool
    def prepare_value(self, value: Any) -> Any: ...
