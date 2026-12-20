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
from netbox.models import ChangeLoggedModel
from netbox.models import PrimaryModel
from ipam.choices import *
from ipam.constants import *
import django.contrib.contenttypes.models
import ipam.models
import ipam.models.fhrp
_T = TypeVar('_T')

__all__ = ('FHRPGroup', 'FHRPGroupAssignment')
class FHRPGroup(PrimaryModel):
    group_id: int
    name: str
    protocol: str
    def get_protocol_display(self) -> str: ...
    auth_type: str | None
    def get_auth_type_display(self) -> str: ...
    auth_key: str
    ip_addresses: RestrictedRelatedManager[ipam.models.IPAddress]
    services: RestrictedRelatedManager[ipam.models.Service]
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    fhrpgroupassignment_set: RestrictedRelatedManager[ipam.models.fhrp.FHRPGroupAssignment]
class FHRPGroupAssignment(ChangeLoggedModel):
    interface_type: django.contrib.contenttypes.models.ContentType
    interface_type_id: int
    interface_id: int
    interface: Any
    interface_id: int
    group: ipam.models.FHRPGroup
    group_id: int
    priority: int
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
