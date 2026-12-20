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
from netbox.tables import NestedGroupModelTable
from netbox.tables import NetBoxTable
from netbox.tables import OrganizationalModelTable
from netbox.tables import PrimaryModelTable
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentTable', 'ContactGroupTable', 'ContactRoleTable', 'ContactTable')
class ContactGroupTable(NestedGroupModelTable):
    contact_count: Any
    tags: Any
class ContactRoleTable(OrganizationalModelTable):
    name: Any
    tags: Any
class ContactTable(PrimaryModelTable):
    name: Any
    groups: Any
    phone: Any
    assignment_count: Any
    tags: Any
class ContactAssignmentTable(NetBoxTable):
    object_type: Any
    object: Any
    contact: Any
    role: Any
    contact_groups: Any
    contact_title: Any
    contact_phone: Any
    contact_email: Any
    contact_address: Any
    contact_link: Any
    contact_description: Any
    tags: Any
    actions: Any
