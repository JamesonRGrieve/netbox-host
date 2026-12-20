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
from utilities.forms.mixins import BackgroundJobMixin
from utilities.forms.mixins import FilterModifierMixin
_T = TypeVar('_T')

__all__ = ('BulkDeleteForm', 'BulkEditForm', 'BulkRenameForm', 'CSVModelForm', 'ConfirmationForm', 'DeleteForm', 'FilterForm', 'TableConfigForm')
class ConfirmationForm(forms.Form):
    return_url: str
    confirm: bool
class DeleteForm(ConfirmationForm):
    changelog_message: str
    def __init__(self, *args: Any, instance: Any = ..., **kwargs: Any) -> None: ...
class BulkEditForm(BackgroundJobMixin, forms.Form):
    nullable_fields: Any
class BulkRenameForm(forms.Form):
    find: str
    replace: str
    use_regex: bool
class BulkDeleteForm(BackgroundJobMixin, ConfirmationForm):
    pk: Any
    changelog_message: str
    def __init__(self, model: Any, *args: Any, **kwargs: Any) -> None: ...
class CSVModelForm(forms.ModelForm):
    id: int
    def __init__(self, *args: Any, headers: Any = ..., **kwargs: Any) -> None: ...
class FilterForm(FilterModifierMixin, forms.Form):
    q: Any
class TableConfigForm(forms.Form):
    available_columns: Any
    columns: Any
    def __init__(self, table: Any, *args: Any, **kwargs: Any) -> None: ...
    @property
    def table_name(self) -> Any: ...
