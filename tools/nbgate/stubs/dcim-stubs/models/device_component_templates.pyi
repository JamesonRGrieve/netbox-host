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
from mptt.models import MPTTModel
from dcim.models.base import PortMappingBase
from dcim.models.mixins import InterfaceValidationMixin
from netbox.models import ChangeLoggedModel
from utilities.tracking import TrackingModelMixin
from dcim.choices import *
from dcim.constants import *
import dcim.models
import dcim.models.device_component_templates
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('ConsolePortTemplate', 'ConsoleServerPortTemplate', 'DeviceBayTemplate', 'FrontPortTemplate', 'InterfaceTemplate', 'InventoryItemTemplate', 'ModuleBayTemplate', 'PortTemplateMapping', 'PowerOutletTemplate', 'PowerPortTemplate', 'RearPortTemplate')
class ComponentTemplateModel(ChangeLoggedModel, TrackingModelMixin):
    device_type: dcim.models.DeviceType
    device_type_id: int
    name: str
    label: str
    description: str
    def __str__(self) -> str: ...
    def instantiate(self, device: Any) -> Any: ...
    def to_objectchange(self, action: Any) -> Any: ...
class ModularComponentTemplateModel(ComponentTemplateModel):
    device_type: dcim.models.DeviceType | None
    device_type_id: int | None
    module_type: dcim.models.ModuleType | None
    module_type_id: int | None
    def to_objectchange(self, action: Any) -> Any: ...
    @staticmethod
    def _resolve_vc_position(value: Any, device: Any) -> Any: ...
    def _resolve_all_placeholders(self, value: Any, module: Any = ..., device: Any = ...) -> Any: ...
    def resolve_name(self, module: Any = ..., device: Any = ...) -> Any: ...
    def resolve_label(self, module: Any = ..., device: Any = ...) -> Any: ...
    def resolve_position(self, module: Any = ..., device: Any = ...) -> Any: ...
class ConsolePortTemplate(ModularComponentTemplateModel):
    type: str | None
    def get_type_display(self) -> str: ...
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
class ConsoleServerPortTemplate(ModularComponentTemplateModel):
    type: str | None
    def get_type_display(self) -> str: ...
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
class PowerPortTemplate(ModularComponentTemplateModel):
    type: str | None
    def get_type_display(self) -> str: ...
    maximum_draw: int | None
    allocated_draw: int | None
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
    poweroutlet_templates: RestrictedRelatedManager[dcim.models.device_component_templates.PowerOutletTemplate]
class PowerOutletTemplate(ModularComponentTemplateModel):
    type: str | None
    def get_type_display(self) -> str: ...
    color: str
    power_port: dcim.models.PowerPortTemplate | None
    power_port_id: int | None
    feed_leg: str | None
    def get_feed_leg_display(self) -> str: ...
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
class InterfaceTemplate(InterfaceValidationMixin, ModularComponentTemplateModel):
    _name: str
    type: str
    def get_type_display(self) -> str: ...
    enabled: bool
    mgmt_only: bool
    bridge: InterfaceTemplate | None
    bridge_id: int | None
    poe_mode: str | None
    def get_poe_mode_display(self) -> str: ...
    poe_type: str | None
    def get_poe_type_display(self) -> str: ...
    rf_role: str | None
    def get_rf_role_display(self) -> str: ...
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
    bridge_interfaces: RestrictedRelatedManager[dcim.models.device_component_templates.InterfaceTemplate]
class PortTemplateMapping(PortMappingBase):
    device_type: dcim.models.DeviceType | None
    device_type_id: int | None
    module_type: dcim.models.ModuleType | None
    module_type_id: int | None
    front_port: dcim.models.FrontPortTemplate
    front_port_id: int
    rear_port: dcim.models.RearPortTemplate
    rear_port_id: int
    def to_yaml(self) -> Any: ...
class FrontPortTemplate(ModularComponentTemplateModel):
    type: str
    def get_type_display(self) -> str: ...
    color: str
    positions: int
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
    mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
class RearPortTemplate(ModularComponentTemplateModel):
    type: str
    def get_type_display(self) -> str: ...
    color: str
    positions: int
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
    mappings: RestrictedRelatedManager[dcim.models.device_component_templates.PortTemplateMapping]
class ModuleBayTemplate(ModularComponentTemplateModel):
    position: str
    enabled: bool
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
class DeviceBayTemplate(ComponentTemplateModel):
    enabled: bool
    component_model: Any
    def instantiate(self, device: Any) -> Any: ...
    def to_yaml(self) -> Any: ...
class InventoryItemTemplate(MPTTModel, ComponentTemplateModel):
    parent: InventoryItemTemplate | None
    parent_id: int | None
    component_type: django.contrib.contenttypes.models.ContentType | None
    component_type_id: int | None
    component_id: int | None
    component: Any
    component_id: int
    role: dcim.models.InventoryItemRole | None
    role_id: int | None
    manufacturer: dcim.models.Manufacturer | None
    manufacturer_id: int | None
    part_id: str
    component_model: Any
    def instantiate(self, **kwargs: Any) -> Any: ...
    child_items: RestrictedRelatedManager[dcim.models.device_component_templates.InventoryItemTemplate]
