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
from django.forms.fields import JSONField as _JSONField
_T = TypeVar('_T')

__all__ = ('BigIntegerField', 'ColorField', 'CommentField', 'JSONField', 'LaxURLField', 'MACAddressField', 'PositiveBigIntegerField', 'QueryField', 'SlugField', 'TagFilterField')
class BigIntegerField(forms.IntegerField):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class PositiveBigIntegerField(BigIntegerField):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class QueryField(forms.CharField):
    ...
class CommentField(forms.CharField):
    widget: Any
    label: Any
    help_text: Any
    def __init__(self, *, label: Any = ..., help_text: Any = ..., required: Any = ..., **kwargs: Any) -> None: ...
class SlugField(forms.SlugField):
    widget: Any
    label: Any
    help_text: Any
    def __init__(self, *, slug_source: Any = ..., label: Any = ..., help_text: Any = ..., **kwargs: Any) -> None: ...
    def get_bound_field(self, form: Any, field_name: Any) -> Any: ...
class ColorField(forms.CharField):
    widget: Any
class TagFilterField(forms.MultipleChoiceField):
    def __init__(self, model: Any, *args: Any, **kwargs: Any) -> None: ...
class LaxURLField(forms.URLField):
    default_validators: Any
class JSONField(_JSONField):
    empty_values: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def prepare_value(self, value: Any) -> Any: ...
class MACAddressField(forms.Field):
    widget: Any
    default_error_messages: dict[str, Any]
    def to_python(self, value: Any) -> Any: ...
