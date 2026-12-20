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
from netbox.models.features import SyncedDataMixin
_T = TypeVar('_T')

__all__ = ('ManagedFile',)
logger: Any
class ManagedFile(SyncedDataMixin, models.Model):
    created: datetime.datetime
    last_updated: datetime.datetime | None
    file_root: str
    def get_file_root_display(self) -> str: ...
    file_path: str
    _netbox_private: bool
    def __str__(self) -> str: ...
    @property
    def name(self) -> Any: ...
    @property
    def full_path(self) -> Any: ...
    def _resolve_root_path(self) -> Any: ...
    def sync_data(self) -> None: ...
    @property
    def storage(self) -> Any: ...
