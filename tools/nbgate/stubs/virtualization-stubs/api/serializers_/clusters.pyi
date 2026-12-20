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
from netbox.api.serializers import OrganizationalModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
from virtualization.choices import *
_T = TypeVar('_T')

__all__ = ('ClusterGroupSerializer', 'ClusterSerializer', 'ClusterTypeSerializer')
class ClusterTypeSerializer(OrganizationalModelSerializer):
    cluster_count: Any
class ClusterGroupSerializer(OrganizationalModelSerializer):
    cluster_count: Any
class ClusterSerializer(PrimaryModelSerializer):
    type: Any
    group: Any
    status: Any
    tenant: Any
    scope_type: Any
    scope_id: int
    scope: Any
    allocated_vcpus: decimal.Decimal
    allocated_memory: int
    allocated_disk: int
    device_count: Any
    virtualmachine_count: Any
