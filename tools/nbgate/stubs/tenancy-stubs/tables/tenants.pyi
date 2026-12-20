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
from netbox.tables import PrimaryModelTable
from tenancy.tables import ContactsColumnMixin
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('TenantGroupTable', 'TenantTable')
class TenantGroupTable(NestedGroupModelTable):
    tenant_count: Any
    tags: Any
class TenantTable(ContactsColumnMixin, PrimaryModelTable):
    name: Any
    group: Any
    tags: Any
