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
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import ContactsMixin
from netbox.models.features import ImageAttachmentsMixin
from netbox.models.mixins import WeightMixin
from utilities.tracking import TrackingModelMixin
from dcim.models.devices import Device
from dcim.models.power import PowerFeed
from dcim.choices import *
from dcim.constants import *
import dcim.models
import dcim.models.cables
import dcim.models.devices
import dcim.models.power
import dcim.models.racks
import ipam.models
import tenancy.models
_T = TypeVar('_T')

__all__ = ('Rack', 'RackGroup', 'RackReservation', 'RackRole', 'RackType')
class RackGroup(OrganizationalModel):
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
class RackBase(WeightMixin, PrimaryModel):
    width: int
    def get_width_display(self) -> str: ...
    u_height: int
    starting_unit: int
    desc_units: bool
    outer_width: int | None
    outer_height: int | None
    outer_depth: int | None
    outer_unit: str | None
    def get_outer_unit_display(self) -> str: ...
    mounting_depth: int | None
    max_weight: int | None
    _abs_max_weight: int | None
class RackType(ImageAttachmentsMixin, RackBase):
    form_factor: str
    def get_form_factor_display(self) -> str: ...
    manufacturer: dcim.models.Manufacturer
    manufacturer_id: int
    model: str
    slug: str
    rack_count: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def full_name(self) -> Any: ...
    @property
    def units(self) -> Any: ...
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
class RackRole(OrganizationalModel):
    color: str
    racks: RestrictedRelatedManager[dcim.models.racks.Rack]
class Rack(ContactsMixin, ImageAttachmentsMixin, TrackingModelMixin, RackBase):
    RACKTYPE_FIELDS: tuple[str, ...]
    form_factor: str | None
    def get_form_factor_display(self) -> str: ...
    rack_type: dcim.models.RackType | None
    rack_type_id: int | None
    name: str
    facility_id: str | None
    site: dcim.models.Site
    site_id: int
    location: dcim.models.Location | None
    location_id: int | None
    group: dcim.models.RackGroup | None
    group_id: int | None
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    status: str
    def get_status_display(self) -> str: ...
    role: dcim.models.RackRole | None
    role_id: int | None
    serial: str
    asset_tag: str | None
    airflow: str | None
    def get_airflow_display(self) -> str: ...
    vlan_groups: RestrictedRelatedManager[ipam.models.VLANGroup]
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    def copy_racktype_attrs(self) -> None: ...
    @property
    def units(self) -> Any: ...
    def get_status_color(self) -> Any: ...
    def get_rack_units(self, user: Any = ..., face: Any = ..., exclude: Any = ..., expand_devices: Any = ...) -> Any: ...
    def get_available_units(self, u_height: Any = ..., rack_face: Any = ..., exclude: Any = ..., ignore_excluded_devices: Any = ...) -> Any: ...
    def get_reserved_units(self) -> Any: ...
    def get_elevation_svg(self, face: Any = ..., user: Any = ..., unit_width: Any = ..., unit_height: Any = ..., legend_width: Any = ..., margin_width: Any = ..., include_images: Any = ..., base_url: Any = ..., highlight_params: Any = ...) -> Any: ...
    def get_0u_devices(self) -> Any: ...
    def get_utilization(self) -> Any: ...
    def get_power_utilization(self) -> Any: ...
    @property
    def total_weight(self) -> Any: ...
    cabletermination_set: RestrictedRelatedManager[dcim.models.cables.CableTermination]
    devices: RestrictedRelatedManager[dcim.models.devices.Device]
    powerfeeds: RestrictedRelatedManager[dcim.models.power.PowerFeed]
    reservations: RestrictedRelatedManager[dcim.models.racks.RackReservation]
class RackReservation(PrimaryModel):
    rack: dcim.models.Rack
    rack_id: int
    units: list[int]
    status: str
    def get_status_display(self) -> str: ...
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    user: settings.AUTH_USER_MODEL
    user_id: int
    description: str
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def unit_list(self) -> Any: ...
    def get_status_color(self) -> Any: ...
    def to_objectchange(self, action: Any) -> Any: ...
