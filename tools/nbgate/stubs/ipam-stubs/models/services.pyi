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
from ipam.choices import *
from ipam.constants import *
import django.contrib.contenttypes.models
import ipam.models
_T = TypeVar('_T')

__all__ = ('Service', 'ServiceTemplate')
class ServiceBase(models.Model):
    protocol: str
    def get_protocol_display(self) -> str: ...
    ports: list[int]
    def __str__(self) -> str: ...
    @property
    def port_list(self) -> Any: ...
class ServiceTemplate(ServiceBase, PrimaryModel):
    name: str
class Service(ContactsMixin, ServiceBase, PrimaryModel):
    parent_object_type: django.contrib.contenttypes.models.ContentType
    parent_object_type_id: int
    parent_object_id: int
    parent: Any
    parent_id: int
    name: str
    ipaddresses: RestrictedManyToManyManager[ipam.models.IPAddress]
    clone_fields: tuple[str, ...]
