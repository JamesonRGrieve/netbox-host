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
from utilities.forms import BulkEditForm
from netbox.forms.mixins import ChangelogMessageMixin
from netbox.forms.mixins import CustomFieldsMixin
from netbox.forms.mixins import OwnerMixin
from extras.choices import *
_T = TypeVar('_T')

__all__ = ('NestedGroupModelBulkEditForm', 'NetBoxModelBulkEditForm', 'OrganizationalModelBulkEditForm', 'PrimaryModelBulkEditForm')
class NetBoxModelBulkEditForm(ChangelogMessageMixin, CustomFieldsMixin, BulkEditForm):
    fieldsets: Any
    pk: Any
    add_tags: Any
    remove_tags: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _get_form_field(self, customfield: Any) -> Any: ...
    def _extend_nullable_fields(self) -> None: ...
class PrimaryModelBulkEditForm(OwnerMixin, NetBoxModelBulkEditForm):
    description: str
    comments: Any
class OrganizationalModelBulkEditForm(OwnerMixin, NetBoxModelBulkEditForm):
    description: str
    comments: Any
class NestedGroupModelBulkEditForm(OwnerMixin, NetBoxModelBulkEditForm):
    description: str
    comments: Any
