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
from utilities.forms.mixins import CheckLastUpdatedMixin
from netbox.forms.mixins import ChangelogMessageMixin
from netbox.forms.mixins import CustomFieldsMixin
from netbox.forms.mixins import OwnerMixin
from netbox.forms.mixins import TagsMixin
from extras.choices import *
_T = TypeVar('_T')

__all__ = ('NestedGroupModelForm', 'NetBoxModelForm', 'OrganizationalModelForm', 'PrimaryModelForm')
class NetBoxModelForm(ChangelogMessageMixin, CheckLastUpdatedMixin, CustomFieldsMixin, TagsMixin, forms.ModelForm[Any]):
    fieldsets: Any
    def _get_content_type(self) -> Any: ...
    def _get_form_field(self, customfield: Any) -> Any: ...
    def _post_clean(self) -> Any: ...
    def _save_m2m(self) -> None: ...
class PrimaryModelForm(OwnerMixin, NetBoxModelForm):
    comments: Any
class OrganizationalModelForm(OwnerMixin, NetBoxModelForm):
    slug: str
    comments: Any
class NestedGroupModelForm(OwnerMixin, NetBoxModelForm):
    slug: str
    comments: Any
