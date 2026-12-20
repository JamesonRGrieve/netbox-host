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
from tenancy.models import *
_T = TypeVar('_T')

__all__ = ('ContactModelFilterForm', 'TenancyFilterForm', 'TenancyForm')
class TenancyForm(forms.Form):
    tenant_group: Any
    tenant: Any
class TenancyFilterForm(forms.Form):
    tenant_group_id: Any
    tenant_id: Any
class ContactModelFilterForm(forms.Form):
    contact: Any
    contact_role: Any
    contact_group: Any
