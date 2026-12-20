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
from django.contrib.contenttypes.models import ContentType
from netbox.models import ChangeLoggedModel
from netbox.models import PrimaryModel
from utilities.serialization import deserialize_object
from utilities.serialization import serialize_object
from dcim.models.device_components import PathEndpoint
from dcim.choices import *
from dcim.constants import *
import dcim.models
import dcim.models.cables
import dcim.models.device_components
import django.contrib.contenttypes.models
import tenancy.models
_T = TypeVar('_T')

__all__ = ('Cable', 'CableBundle', 'CablePath', 'CableTermination')
logger: Any
trace_paths: Any
class CableBundle(PrimaryModel):
    name: str
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    cables: RestrictedRelatedManager[dcim.models.cables.Cable]
class Cable(PrimaryModel):
    _deletion_tracking: Any
    type: str | None
    def get_type_display(self) -> str: ...
    status: str
    def get_status_display(self) -> str: ...
    profile: str
    def get_profile_display(self) -> str: ...
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    label: str
    color: str
    length: decimal.Decimal | None
    length_unit: str | None
    def get_length_unit_display(self) -> str: ...
    _abs_length: decimal.Decimal | None
    bundle: dcim.models.CableBundle | None
    bundle_id: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_status_color(self) -> Any: ...
    @property
    def profile_class(self) -> Any: ...
    def _get_x_terminations(self, side: Any) -> Any: ...
    def _set_x_terminations(self, side: Any, value: Any) -> None: ...
    @property
    def a_terminations(self) -> Any: ...
    @a_terminations.setter
    def a_terminations(self, value: Any) -> None: ...
    @property
    def b_terminations(self) -> Any: ...
    @b_terminations.setter
    def b_terminations(self, value: Any) -> None: ...
    @property
    def color_name(self) -> Any: ...
    @classmethod
    def _is_being_deleted(cls, pk: Any) -> Any: ...
    def clone(self) -> Any: ...
    def serialize_object(self, exclude: Any = ...) -> Any: ...
    @classmethod
    def deserialize_object(cls, data: Any, pk: Any = ...) -> Any: ...
    def get_terminations(self) -> Any: ...
    def update_terminations(self, force: Any = ...) -> None: ...
    terminations: RestrictedRelatedManager[dcim.models.cables.CableTermination]
class CableTermination(ChangeLoggedModel):
    cable: dcim.models.Cable
    cable_id: int
    cable_end: str
    def get_cable_end_display(self) -> str: ...
    termination_type: django.contrib.contenttypes.models.ContentType
    termination_type_id: int
    termination_id: int
    termination: Any
    termination_id: int
    connector: int | None
    positions: list[int] | None
    _device: dcim.models.Device | None
    _device_id: int | None
    _rack: dcim.models.Rack | None
    _rack_id: int | None
    _location: dcim.models.Location | None
    _location_id: int | None
    _site: dcim.models.Site | None
    _site_id: int | None
    def __str__(self) -> str: ...
    def cache_related_objects(self) -> None: ...
    def to_objectchange(self, action: Any) -> Any: ...
class CablePath(models.Model):
    path: list[Any]
    is_active: bool
    is_complete: bool
    is_split: bool
    _nodes: Any
    _netbox_private: bool
    def __str__(self) -> str: ...
    @property
    def origin_type(self) -> Any: ...
    @property
    def destination_type(self) -> Any: ...
    @property
    def _path_decompiled(self) -> Any: ...
    path_objects: dcim.models._path_decompiled
    path_objects_id: int
    @property
    def origins(self) -> Any: ...
    @property
    def destinations(self) -> Any: ...
    @property
    def segment_count(self) -> Any: ...
    @classmethod
    def from_origin(cls, terminations: Any) -> Any: ...
    def retrace(self) -> None: ...
    def get_cable_ids(self) -> Any: ...
    def get_total_length(self) -> Any: ...
    def get_split_nodes(self) -> Any: ...
    def get_asymmetric_nodes(self) -> Any: ...
    pathendpoint_set: RestrictedRelatedManager[dcim.models.device_components.PathEndpoint]
