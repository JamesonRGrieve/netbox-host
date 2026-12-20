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
from taggit.managers import TaggableManager
from netbox.models.deletion import DeleteMixin
from utilities.serialization import serialize_object
from extras.choices import *
import core.models
import extras.models
import tenancy.models
_T = TypeVar('_T')

__all__ = ('BookmarksMixin', 'ChangeLoggingMixin', 'CloningMixin', 'ContactsMixin', 'CustomFieldsMixin', 'CustomLinksMixin', 'CustomValidationMixin', 'EventRulesMixin', 'ExportTemplatesMixin', 'ImageAttachmentsMixin', 'JobsMixin', 'JournalingMixin', 'NotificationsMixin', 'SyncedDataMixin', 'TagsMixin', 'get_model_features', 'has_feature', 'model_is_public', 'register_models')
class ChangeLoggingMixin(DeleteMixin, models.Model):
    created: datetime.datetime | None
    last_updated: datetime.datetime | None
    def serialize_object(self, exclude: Any = ...) -> Any: ...
    def snapshot(self) -> None: ...
    def to_objectchange(self, action: Any) -> Any: ...
class CloningMixin(models.Model):
    def clone(self) -> Any: ...
class CustomFieldsMixin(models.Model):
    custom_field_data: dict[str, Any]
    @property
    def cf(self) -> Any: ...
    @property
    def custom_fields(self) -> Any: ...
    def get_custom_fields(self, omit_hidden: Any = ...) -> Any: ...
    def get_custom_fields_by_group(self) -> Any: ...
    def populate_custom_field_defaults(self) -> None: ...
class CustomLinksMixin(models.Model):
    ...
class CustomValidationMixin(models.Model):
    ...
class ExportTemplatesMixin(models.Model):
    ...
class ImageAttachmentsMixin(models.Model):
    images: RestrictedRelatedManager[extras.models.ImageAttachment]
class ContactsMixin(models.Model):
    contacts: RestrictedRelatedManager[tenancy.models.ContactAssignment]
    def get_contacts(self, inherited: Any = ...) -> Any: ...
class BookmarksMixin(models.Model):
    bookmarks: RestrictedRelatedManager[extras.models.Bookmark]
class NotificationsMixin(models.Model):
    subscriptions: RestrictedRelatedManager[extras.models.Subscription]
class JobsMixin(models.Model):
    jobs: RestrictedRelatedManager[core.models.Job]
    def get_latest_jobs(self) -> Any: ...
class JournalingMixin(models.Model):
    journal_entries: RestrictedRelatedManager[extras.models.JournalEntry]
class TagsMixin(models.Model):
    tags: TaggableManager
class EventRulesMixin(models.Model):
    ...
class SyncedDataMixin(models.Model):
    data_source: core.models.DataSource | None
    data_source_id: int | None
    data_file: core.models.DataFile | None
    data_file_id: int | None
    data_path: str
    auto_sync_enabled: bool
    data_synced: datetime.datetime | None
    @property
    def is_synced(self) -> Any: ...
    def resolve_data_file(self) -> Any: ...
    def sync(self, save: Any = ...) -> None: ...
    def sync_data(self) -> Any: ...
def model_is_public(model: Any) -> Any: ...
def get_model_features(model: Any) -> Any: ...
def has_feature(model_or_ct: Any, feature: Any) -> Any: ...
def register_models(*models: Any) -> None: ...
