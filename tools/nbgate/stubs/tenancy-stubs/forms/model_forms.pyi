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
from netbox.forms import NestedGroupModelForm
from netbox.forms import NetBoxModelForm
from netbox.forms import OrganizationalModelForm
from netbox.forms import PrimaryModelForm
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentForm', 'ContactForm', 'ContactGroupForm', 'ContactRoleForm', 'TenantForm', 'TenantGroupForm')
class TenantGroupForm(NestedGroupModelForm):
    parent: Any
    fieldsets: Any
class TenantForm(PrimaryModelForm):
    slug: str
    group: Any
    fieldsets: Any
class ContactGroupForm(NestedGroupModelForm):
    parent: Any
    fieldsets: Any
class ContactRoleForm(OrganizationalModelForm):
    fieldsets: Any
class ContactForm(PrimaryModelForm):
    groups: Any
    link: str
    fieldsets: Any
class ContactAssignmentForm(NetBoxModelForm):
    group: Any
    contact: Any
    role: Any
    fieldsets: Any
