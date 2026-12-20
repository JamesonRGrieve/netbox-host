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
from netbox.forms import NestedGroupModelBulkEditForm
from netbox.forms import NetBoxModelBulkEditForm
from netbox.forms import OrganizationalModelBulkEditForm
from netbox.forms import PrimaryModelBulkEditForm
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentBulkEditForm', 'ContactBulkEditForm', 'ContactGroupBulkEditForm', 'ContactRoleBulkEditForm', 'TenantBulkEditForm', 'TenantGroupBulkEditForm')
class TenantGroupBulkEditForm(NestedGroupModelBulkEditForm):
    parent: Any
    model: Any
    nullable_fields: tuple[str, ...]
class TenantBulkEditForm(PrimaryModelBulkEditForm):
    group: Any
    model: Any
    fieldsets: Any
    nullable_fields: tuple[str, ...]
class ContactGroupBulkEditForm(NestedGroupModelBulkEditForm):
    parent: Any
    model: Any
    fieldsets: Any
    nullable_fields: tuple[str, ...]
class ContactRoleBulkEditForm(OrganizationalModelBulkEditForm):
    model: Any
    fieldsets: Any
    nullable_fields: tuple[str, ...]
class ContactBulkEditForm(PrimaryModelBulkEditForm):
    add_groups: Any
    remove_groups: Any
    title: str
    phone: str
    email: str
    address: str
    link: str
    model: Any
    fieldsets: Any
    nullable_fields: tuple[str, ...]
class ContactAssignmentBulkEditForm(NetBoxModelBulkEditForm):
    contact: Any
    role: Any
    priority: Any
    model: Any
    fieldsets: Any
    nullable_fields: tuple[str, ...]
