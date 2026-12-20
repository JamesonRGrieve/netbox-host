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
import django_filters
from netbox.filtersets import NestedGroupModelFilterSet
from netbox.filtersets import NetBoxModelFilterSet
from netbox.filtersets import OrganizationalModelFilterSet
from netbox.filtersets import PrimaryModelFilterSet
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactAssignmentFilterSet', 'ContactFilterSet', 'ContactGroupFilterSet', 'ContactModelFilterSet', 'ContactRoleFilterSet', 'TenancyFilterSet', 'TenantFilterSet', 'TenantGroupFilterSet')
class ContactGroupFilterSet(NestedGroupModelFilterSet):
    parent_id: Any
    parent: Any
    ancestor_id: Any
    ancestor: Any
    contact_id: Any
class ContactRoleFilterSet(OrganizationalModelFilterSet):
    ...
class ContactFilterSet(PrimaryModelFilterSet):
    group_id: Any
    group: Any
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class ContactAssignmentFilterSet(NetBoxModelFilterSet):
    q: Any
    object_type: Any
    contact_id: Any
    group_id: Any
    group: Any
    role_id: Any
    role: Any
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class ContactModelFilterSet(django_filters.FilterSet):
    contact: Any
    contact_role: Any
    contact_group: Any
class TenantGroupFilterSet(NestedGroupModelFilterSet):
    parent_id: Any
    parent: Any
    ancestor_id: Any
    ancestor: Any
class TenantFilterSet(PrimaryModelFilterSet, ContactModelFilterSet):
    group_id: Any
    group: Any
    def search(self, queryset: Any, name: Any, value: Any) -> Any: ...
class TenancyFilterSet(django_filters.FilterSet):
    tenant_group_id: Any
    tenant_group: Any
    tenant_id: Any
    tenant: Any
