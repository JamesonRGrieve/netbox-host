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

VRF_RD_MAX_LENGTH: int
PREFIX_LENGTH_MIN: int
PREFIX_LENGTH_MAX: int
IPADDRESS_ASSIGNMENT_MODELS: Any
IPADDRESS_MASK_LENGTH_MIN: int
IPADDRESS_MASK_LENGTH_MAX: int
IPADDRESS_ROLES_NONUNIQUE: Any
FHRPGROUPASSIGNMENT_PRIORITY_MIN: int
FHRPGROUPASSIGNMENT_PRIORITY_MAX: int
FHRP_PROTOCOL_ROLE_MAPPINGS: dict[str, Any]
VLAN_VID_MIN: int
VLAN_VID_MAX: int
VLANGROUP_SCOPE_TYPES: tuple[str, ...]
SERVICE_ASSIGNMENT_MODELS: Any
SERVICE_PORT_MIN: int
SERVICE_PORT_MAX: int
