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
from utilities.forms.mixins import FilterModifierMixin
from netbox.forms.mixins import CustomFieldsMixin
from netbox.forms.mixins import OwnerFilterMixin
from netbox.forms.mixins import SavedFiltersMixin
from extras.choices import *
_T = TypeVar('_T')

__all__ = ('NestedGroupModelFilterSetForm', 'NetBoxModelFilterSetForm', 'OrganizationalModelFilterSetForm', 'PrimaryModelFilterSetForm')
class NetBoxModelFilterSetForm(FilterModifierMixin, CustomFieldsMixin, SavedFiltersMixin, forms.Form):
    q: Any
    selector_fields: tuple[str, ...]
    def _get_custom_fields(self, content_type: Any) -> Any: ...
    def _get_form_field(self, customfield: Any) -> Any: ...
class PrimaryModelFilterSetForm(OwnerFilterMixin, NetBoxModelFilterSetForm):
    ...
class OrganizationalModelFilterSetForm(OwnerFilterMixin, NetBoxModelFilterSetForm):
    ...
class NestedGroupModelFilterSetForm(OwnerFilterMixin, NetBoxModelFilterSetForm):
    ...
