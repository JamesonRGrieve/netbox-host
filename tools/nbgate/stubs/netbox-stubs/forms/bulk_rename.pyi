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
from utilities.forms import BulkRenameForm
from netbox.forms.mixins import ChangelogMessageMixin
_T = TypeVar('_T')

__all__ = ('NetBoxModelBulkRenameForm',)
class NetBoxModelBulkRenameForm(ChangelogMessageMixin, BulkRenameForm):
    ...
