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
from django.conf import settings
from extras.models.mixins import RenderTemplateMixin
from netbox.models import ChangeLoggedModel
from netbox.models.features import CloningMixin
from netbox.models.features import CustomFieldsMixin
from netbox.models.features import CustomLinksMixin
from netbox.models.features import ExportTemplatesMixin
from netbox.models.features import SyncedDataMixin
from netbox.models.features import TagsMixin
from netbox.models.mixins import OwnerMixin
from extras.choices import *
from extras.constants import *
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('Bookmark', 'CustomLink', 'EventRule', 'ExportTemplate', 'ImageAttachment', 'JournalEntry', 'SavedFilter', 'TableConfig', 'Webhook')
class EventRule(CustomFieldsMixin, ExportTemplatesMixin, OwnerMixin, TagsMixin, ChangeLoggedModel):
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    name: str
    description: str
    event_types: list[str]
    enabled: bool
    conditions: Any | None
    action_type: str
    def get_action_type_display(self) -> str: ...
    action_object_type: django.contrib.contenttypes.models.ContentType
    action_object_type_id: int
    action_object_id: int | None
    action_object: Any
    action_object_id: int
    action_data: Any | None
    comments: str
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def eval_conditions(self, data: Any) -> Any: ...
class Webhook(CustomFieldsMixin, ExportTemplatesMixin, TagsMixin, OwnerMixin, ChangeLoggedModel):
    name: str
    description: str
    payload_url: str
    http_method: str
    def get_http_method_display(self) -> str: ...
    http_content_type: str
    additional_headers: str
    body_template: str
    secret: str
    ssl_verification: bool
    ca_file_path: str | None
    events: RestrictedRelatedManager[EventRule]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def render_headers(self, context: Any) -> Any: ...
    def render_body(self, context: Any) -> Any: ...
    def render_payload_url(self, context: Any) -> Any: ...
class CustomLink(CloningMixin, ExportTemplatesMixin, OwnerMixin, ChangeLoggedModel):
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    name: str
    enabled: bool
    link_text: str
    link_url: str
    weight: int
    group_name: str
    button_class: str
    def get_button_class_display(self) -> str: ...
    new_window: bool
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def render(self, context: Any) -> Any: ...
class ExportTemplate(SyncedDataMixin, CloningMixin, ExportTemplatesMixin, OwnerMixin, ChangeLoggedModel, RenderTemplateMixin):
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    name: str
    description: str
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def sync_data(self) -> None: ...
    def get_context(self, context: Any = ..., queryset: Any = ...) -> Any: ...
class SavedFilter(CloningMixin, ExportTemplatesMixin, OwnerMixin, ChangeLoggedModel):
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    name: str
    slug: str
    description: str
    user: settings.AUTH_USER_MODEL | None
    user_id: int | None
    weight: int
    enabled: bool
    shared: bool
    parameters: Any
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    @property
    def url_params(self) -> Any: ...
class TableConfig(CloningMixin, ChangeLoggedModel):
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    table: str
    name: str
    description: str
    user: settings.AUTH_USER_MODEL | None
    user_id: int | None
    weight: int
    enabled: bool
    shared: bool
    columns: list[str]
    ordering: list[str] | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    @property
    def table_class(self) -> Any: ...
    @property
    def ordering_items(self) -> Any: ...
class ImageAttachment(ChangeLoggedModel):
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    parent: Any
    parent_id: int
    image: Any
    image_height: int
    image_width: int
    name: str
    description: str
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def filename(self) -> Any: ...
    @property
    def html_tag(self) -> Any: ...
    @property
    def size(self) -> Any: ...
    def to_objectchange(self, action: Any) -> Any: ...
class JournalEntry(CustomFieldsMixin, CustomLinksMixin, TagsMixin, ExportTemplatesMixin, ChangeLoggedModel):
    assigned_object_type: django.contrib.contenttypes.models.ContentType
    assigned_object_type_id: int
    assigned_object_id: int
    assigned_object: Any
    assigned_object_id: int
    created_by: settings.AUTH_USER_MODEL | None
    created_by_id: int | None
    kind: str
    def get_kind_display(self) -> str: ...
    comments: str
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def get_kind_color(self) -> Any: ...
class Bookmark(models.Model):
    created: datetime.datetime
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    user: settings.AUTH_USER_MODEL
    user_id: int
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
