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
from netbox.forms import NestedGroupModelFilterSetForm
from netbox.forms import NetBoxModelFilterSetForm
from netbox.forms import OrganizationalModelFilterSetForm
from netbox.forms import PrimaryModelFilterSetForm
from tenancy.forms.forms import ContactModelFilterForm
from tenancy.choices import *
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentFilterForm', 'ContactFilterForm', 'ContactGroupFilterForm', 'ContactRoleFilterForm', 'TenantFilterForm', 'TenantGroupFilterForm')
class TenantGroupFilterForm(NestedGroupModelFilterSetForm):
    model: Any
    fieldsets: Any
    parent_id: Any
    tag: Any
class TenantFilterForm(ContactModelFilterForm, PrimaryModelFilterSetForm):
    model: Any
    fieldsets: Any
    group_id: Any
    tag: Any
class ContactGroupFilterForm(NestedGroupModelFilterSetForm):
    model: Any
    fieldsets: Any
    parent_id: Any
    tag: Any
class ContactRoleFilterForm(OrganizationalModelFilterSetForm):
    model: Any
    fieldsets: Any
    tag: Any
class ContactFilterForm(PrimaryModelFilterSetForm):
    model: Any
    fieldsets: Any
    group_id: Any
    tag: Any
class ContactAssignmentFilterForm(NetBoxModelFilterSetForm):
    model: Any
    fieldsets: Any
    object_type_id: Any
    group_id: Any
    contact_id: Any
    role_id: Any
    priority: Any
    tag: Any
