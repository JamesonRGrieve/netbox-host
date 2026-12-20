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

__all__ = ('ContentTypeChoiceField', 'ContentTypeMultipleChoiceField')
class ContentTypeChoiceMixin:
    def __init__(self, queryset: Any, *args: Any, **kwargs: Any) -> None: ...
    def label_from_instance(self, obj: Any) -> Any: ...
class ContentTypeChoiceField(ContentTypeChoiceMixin, forms.ModelChoiceField):
    ...
class ContentTypeMultipleChoiceField(ContentTypeChoiceMixin, forms.ModelMultipleChoiceField):
    ...
