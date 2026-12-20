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
import django_tables2 as tables
from tenancy.tables.template_code import *
_T = TypeVar('_T')

__all__ = ('ContactsColumnMixin', 'TenancyColumnsMixin', 'TenantColumn', 'TenantGroupColumn')
class TenantColumn(tables.TemplateColumn):
    template_code: Any
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def value(self, value: Any) -> Any: ...
class TenantGroupColumn(tables.TemplateColumn):
    template_code: Any
    def __init__(self, accessor: Any = ..., *args: Any, **kwargs: Any) -> None: ...
    def value(self, value: Any) -> Any: ...
class TenancyColumnsMixin(tables.Table):
    tenant_group: Any
    tenant: Any
class ContactsColumnMixin(tables.Table):
    contacts: Any
