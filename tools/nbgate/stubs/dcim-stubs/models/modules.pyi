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
from extras.models import ConfigContextModel
from netbox.models import PrimaryModel
from netbox.models.features import ImageAttachmentsMixin
from netbox.models.mixins import WeightMixin
from utilities.tracking import TrackingModelMixin
from dcim.choices import *
from dcim.models.device_components import *
import dcim.models
import dcim.models.device_component_templates
import dcim.models.modules
_T = TypeVar('_T')

__all__ = ('Module', 'ModuleType', 'ModuleTypeProfile')
class ModuleTypeProfile(PrimaryModel):
    name: str
    schema: Any | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    module_types: RestrictedRelatedManager[dcim.models.modules.ModuleType]
class ModuleType(ImageAttachmentsMixin, PrimaryModel, WeightMixin):
    profile: dcim.models.ModuleTypeProfile | None
    profile_id: int | None
    manufacturer: dcim.models.Manufacturer
    manufacturer_id: int
    model: str
    part_number: str
    airflow: str | None
    def get_airflow_display(self) -> str: ...
    attribute_data: Any | None
    module_count: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def full_name(self) -> Any: ...
    @property
    def attributes(self) -> Any: ...
    def to_yaml(self) -> Any: ...
    port_mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
    instances: RestrictedRelatedManager[dcim.models.modules.Module]
class Module(TrackingModelMixin, PrimaryModel, ConfigContextModel):
    device: dcim.models.Device
    device_id: int
    module_bay: dcim.models.ModuleBay
    module_bay_id: int
    module_type: dcim.models.ModuleType
    module_type_id: int
    status: str
    def get_status_display(self) -> str: ...
    serial: str
    asset_tag: str | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
