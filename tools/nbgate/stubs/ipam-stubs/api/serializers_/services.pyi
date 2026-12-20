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
from netbox.api.serializers import PrimaryModelSerializer
from ipam.choices import *
_T = TypeVar('_T')

__all__ = ('ServiceSerializer', 'ServiceTemplateSerializer')
class ServiceTemplateSerializer(PrimaryModelSerializer):
    protocol: Any
class ServiceSerializer(PrimaryModelSerializer):
    protocol: Any
    ipaddresses: Any
    parent_object_type: Any
    parent: Any
