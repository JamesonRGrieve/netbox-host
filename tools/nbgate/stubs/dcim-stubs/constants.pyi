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
_T = TypeVar('_T')

DEVICETYPE_IMAGE_FORMATS: str
RACK_U_HEIGHT_DEFAULT: int
RACK_U_HEIGHT_MAX: int
RACK_ELEVATION_BORDER_WIDTH: int
RACK_ELEVATION_DEFAULT_LEGEND_WIDTH: int
RACK_ELEVATION_DEFAULT_MARGIN_WIDTH: int
RACK_STARTING_UNIT_DEFAULT: int
CABLE_CONNECTOR_MIN: int
CABLE_CONNECTOR_MAX: int
CABLE_POSITION_MIN: int
CABLE_POSITION_MAX: int
PORT_POSITION_MIN: int
PORT_POSITION_MAX: int
INTERFACE_MTU_MIN: int
INTERFACE_MTU_MAX: int
VIRTUAL_IFACE_TYPES: Any
WIRELESS_IFACE_TYPES: Any
NONCONNECTABLE_IFACE_TYPES: Any
MODULE_TOKEN: str
VC_POSITION_RE: Any
MODULAR_COMPONENT_TEMPLATE_MODELS: Any
MODULAR_COMPONENT_MODELS: Any
CABLE_TRACE_SVG_DEFAULT_WIDTH: int
CABLE_TERMINATION_MODELS: Any
COMPATIBLE_TERMINATION_TYPES: dict[str, Any]
LOCATION_SCOPE_TYPES: tuple[str, ...]
MACADDRESS_ASSIGNMENT_MODELS: Any
