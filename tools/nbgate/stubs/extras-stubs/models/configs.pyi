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
from extras.models.mixins import RenderTemplateMixin
from netbox.models import ChangeLoggedModel
from netbox.models import PrimaryModel
from netbox.models.features import CloningMixin
from netbox.models.features import CustomLinksMixin
from netbox.models.features import ExportTemplatesMixin
from netbox.models.features import SyncedDataMixin
from netbox.models.features import TagsMixin
from netbox.models.mixins import OwnerMixin
import dcim.models
import dcim.models.devices
import extras.models
import extras.models.configs
import tenancy.models
import virtualization.models
_T = TypeVar('_T')

__all__ = ('ConfigContext', 'ConfigContextModel', 'ConfigContextProfile', 'ConfigTemplate')
class ConfigContextProfile(SyncedDataMixin, PrimaryModel):
    name: str
    description: str
    schema: Any | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def sync_data(self) -> None: ...
    config_contexts: RestrictedRelatedManager[extras.models.configs.ConfigContext]
class ConfigContext(SyncedDataMixin, CloningMixin, CustomLinksMixin, OwnerMixin, ChangeLoggedModel):
    name: str
    profile: extras.models.ConfigContextProfile | None
    profile_id: int | None
    weight: int
    description: str
    is_active: bool
    regions: RestrictedManyToManyManager[dcim.models.Region]
    site_groups: RestrictedManyToManyManager[dcim.models.SiteGroup]
    sites: RestrictedManyToManyManager[dcim.models.Site]
    locations: RestrictedManyToManyManager[dcim.models.Location]
    device_types: RestrictedManyToManyManager[dcim.models.DeviceType]
    roles: RestrictedManyToManyManager[dcim.models.DeviceRole]
    platforms: RestrictedManyToManyManager[dcim.models.Platform]
    cluster_types: RestrictedManyToManyManager[virtualization.models.ClusterType]
    cluster_groups: RestrictedManyToManyManager[virtualization.models.ClusterGroup]
    clusters: RestrictedManyToManyManager[virtualization.models.Cluster]
    tenant_groups: RestrictedManyToManyManager[tenancy.models.TenantGroup]
    tenants: RestrictedManyToManyManager[tenancy.models.Tenant]
    tags: RestrictedManyToManyManager[extras.models.Tag]
    data: Any
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def sync_data(self) -> None: ...
class ConfigContextModel(models.Model):
    local_context_data: Any | None
    def get_config_context(self) -> Any: ...
class ConfigTemplate(RenderTemplateMixin, SyncedDataMixin, CustomLinksMixin, ExportTemplatesMixin, OwnerMixin, TagsMixin, ChangeLoggedModel):
    name: str
    description: str
    debug: bool
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def sync_data(self) -> None: ...
    def format_render_error(self, exc: Any) -> Any: ...
    device_roles: RestrictedRelatedManager[dcim.models.devices.DeviceRole]
    platforms: RestrictedRelatedManager[dcim.models.devices.Platform]
