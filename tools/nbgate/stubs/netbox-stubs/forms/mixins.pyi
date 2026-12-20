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
from extras.choices import *
from extras.models import *
_T = TypeVar('_T')

__all__ = ('ChangelogMessageMixin', 'CustomFieldsMixin', 'OwnerFilterMixin', 'OwnerMixin', 'SavedFiltersMixin', 'TagsMixin')
class ChangelogMessageMixin(forms.Form):
    changelog_message: str
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class CustomFieldsMixin:
    model: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _get_content_type(self) -> Any: ...
    def _get_custom_fields(self, content_type: Any) -> Any: ...
    def _get_form_field(self, customfield: Any) -> Any: ...
    def _append_customfield_fields(self) -> None: ...
class SavedFiltersMixin(forms.Form):
    filter_id: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class TagsMixin(forms.Form):
    tags: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
class OwnerMixin(forms.Form):
    owner_group: Any
    owner: Any
class OwnerFilterMixin(forms.Form):
    owner_group_id: Any
    owner_id: Any
