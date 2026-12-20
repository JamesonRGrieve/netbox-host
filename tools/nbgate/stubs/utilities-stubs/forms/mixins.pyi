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
from decimal import Decimal
from django import forms
_T = TypeVar('_T')

__all__ = ('FORM_FIELD_LOOKUPS', 'BackgroundJobMixin', 'CheckLastUpdatedMixin', 'DistanceValidationMixin', 'FilterModifierMixin')
FORM_FIELD_LOOKUPS: dict[str, Any]
class BackgroundJobMixin(forms.Form):
    background_job: bool
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class CheckLastUpdatedMixin(forms.Form):
    _init_time: decimal.Decimal
class DistanceValidationMixin(forms.Form):
    distance: decimal.Decimal
class FilterModifierMixin:
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _enhance_fields_with_modifiers(self) -> None: ...
    def _get_lookup_choices(self, field: Any) -> Any: ...
    def _verify_lookups_with_filterset(self, field_name: Any, lookups: Any, filterset: Any) -> Any: ...
