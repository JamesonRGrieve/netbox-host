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

__all__ = ('DynamicChoiceField', 'DynamicModelChoiceField', 'DynamicModelMultipleChoiceField', 'DynamicMultipleChoiceField')
class DynamicChoiceField(forms.ChoiceField):
    def get_bound_field(self, form: Any, field_name: Any) -> Any: ...
class DynamicMultipleChoiceField(forms.MultipleChoiceField):
    def get_bound_field(self, form: Any, field_name: Any) -> Any: ...
class DynamicModelChoiceMixin:
    filter: Any
    widget: Any
    def __init__(self, queryset: Any, *, query_params: Any = ..., initial_params: Any = ..., null_option: Any = ..., disabled_indicator: Any = ..., context: Any = ..., selector: Any = ..., quick_add: Any = ..., quick_add_params: Any = ..., **kwargs: Any) -> None: ...
    def widget_attrs(self, widget: Any) -> Any: ...
    def get_bound_field(self, form: Any, field_name: Any) -> Any: ...
class DynamicModelChoiceField(DynamicModelChoiceMixin, forms.ModelChoiceField):
    ...
class DynamicModelMultipleChoiceField(DynamicModelChoiceMixin, forms.ModelMultipleChoiceField):
    filter: Any
    widget: Any
