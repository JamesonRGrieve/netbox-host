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
from netbox.models import PrimaryModel
from netbox.models.features import JobsMixin
from core.choices import *
import core.models
import core.models.data
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('AutoSyncRecord', 'DataFile', 'DataSource')
logger: Any
class DataSource(JobsMixin, PrimaryModel):
    name: str
    type: str
    source_url: str
    status: str
    def get_status_display(self) -> str: ...
    enabled: bool
    sync_interval: int | None
    def get_sync_interval_display(self) -> str: ...
    ignore_rules: str
    parameters: Any | None
    last_synced: datetime.datetime | None
    def __str__(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def get_type_display(self) -> Any: ...
    def get_status_color(self) -> Any: ...
    @property
    def url_scheme(self) -> Any: ...
    @property
    def backend_class(self) -> Any: ...
    @property
    def ready_for_sync(self) -> Any: ...
    def to_objectchange(self, action: Any) -> Any: ...
    def get_backend(self) -> Any: ...
    def sync(self) -> None: ...
    def _walk(self, root: Any) -> Any: ...
    def _ignore(self, file_path: Any) -> Any: ...
    datafiles: RestrictedRelatedManager[core.models.data.DataFile]
class DataFile(models.Model):
    created: datetime.datetime
    last_updated: datetime.datetime
    source: core.models.DataSource
    source_id: int
    path: str
    size: int
    hash: str
    data: bytes
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def data_as_string(self) -> Any: ...
    def get_data(self) -> Any: ...
    def refresh_from_disk(self, source_root: Any) -> Any: ...
class AutoSyncRecord(models.Model):
    datafile: DataFile
    datafile_id: int
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    _netbox_private: bool
