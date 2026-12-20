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
from netbox.api.serializers import NetBoxModelSerializer
from netbox.api.serializers import OrganizationalModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
from vpn.choices import *
_T = TypeVar('_T')

__all__ = ('TunnelGroupSerializer', 'TunnelSerializer', 'TunnelTerminationSerializer')
class TunnelGroupSerializer(OrganizationalModelSerializer):
    tunnel_count: Any
class TunnelSerializer(PrimaryModelSerializer):
    status: Any
    group: Any
    encapsulation: Any
    ipsec_profile: Any
    tenant: Any
    terminations_count: Any
class TunnelTerminationSerializer(NetBoxModelSerializer):
    tunnel: Any
    role: Any
    termination_type: Any
    termination: Any
    outside_ip: Any
