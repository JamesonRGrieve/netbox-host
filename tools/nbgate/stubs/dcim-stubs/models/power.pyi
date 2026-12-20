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
from netbox.models.features import ContactsMixin
from netbox.models.features import ImageAttachmentsMixin
from dcim.models.device_components import CabledObjectModel
from dcim.models.device_components import PathEndpoint
from dcim.choices import *
import dcim.models
import dcim.models.power
import tenancy.models
_T = TypeVar('_T')

__all__ = ('PowerFeed', 'PowerPanel')
class PowerPanel(ContactsMixin, ImageAttachmentsMixin, PrimaryModel):
    site: dcim.models.Site
    site_id: int
    location: dcim.models.Location | None
    location_id: int | None
    name: str
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    powerfeeds: RestrictedRelatedManager[dcim.models.power.PowerFeed]
class PowerFeed(PrimaryModel, PathEndpoint, CabledObjectModel):
    power_panel: dcim.models.PowerPanel
    power_panel_id: int
    rack: dcim.models.Rack | None
    rack_id: int | None
    name: str
    status: str
    def get_status_display(self) -> str: ...
    type: str
    def get_type_display(self) -> str: ...
    supply: str
    def get_supply_display(self) -> str: ...
    phase: str
    def get_phase_display(self) -> str: ...
    voltage: int
    amperage: int
    max_utilization: int
    available_power: int
    tenant: tenancy.models.Tenant | None
    tenant_id: int | None
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    @property
    def parent_object(self) -> Any: ...
    def get_type_color(self) -> Any: ...
    def get_status_color(self) -> Any: ...
