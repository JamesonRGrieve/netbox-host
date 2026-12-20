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
from utilities.forms import CSVModelForm
from netbox.forms.model_forms import NetBoxModelForm
from extras.choices import *
_T = TypeVar('_T')

__all__ = ('NestedGroupModelImportForm', 'NetBoxModelImportForm', 'OrganizationalModelImportForm', 'OwnerCSVMixin', 'PrimaryModelImportForm')
class NetBoxModelImportForm(CSVModelForm, NetBoxModelForm):
    tags: Any
    def _get_custom_fields(self, content_type: Any) -> Any: ...
    def _get_form_field(self, customfield: Any) -> Any: ...
class OwnerCSVMixin(forms.Form):
    owner: Any
class PrimaryModelImportForm(OwnerCSVMixin, NetBoxModelImportForm):
    ...
class OrganizationalModelImportForm(OwnerCSVMixin, NetBoxModelImportForm):
    slug: str
class NestedGroupModelImportForm(OwnerCSVMixin, NetBoxModelImportForm):
    slug: str
