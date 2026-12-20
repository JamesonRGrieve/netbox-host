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
from netbox.forms import NestedGroupModelImportForm
from netbox.forms import NetBoxModelImportForm
from netbox.forms import OrganizationalModelImportForm
from netbox.forms import PrimaryModelImportForm
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentImportForm', 'ContactGroupImportForm', 'ContactImportForm', 'ContactRoleImportForm', 'TenantGroupImportForm', 'TenantImportForm')
class TenantGroupImportForm(NestedGroupModelImportForm):
    parent: Any
class TenantImportForm(PrimaryModelImportForm):
    slug: str
    group: Any
class ContactGroupImportForm(NestedGroupModelImportForm):
    parent: Any
class ContactRoleImportForm(OrganizationalModelImportForm):
    ...
class ContactImportForm(PrimaryModelImportForm):
    groups: Any
    link: str
class ContactAssignmentImportForm(NetBoxModelImportForm):
    object_type: Any
    contact: Any
    role: Any
