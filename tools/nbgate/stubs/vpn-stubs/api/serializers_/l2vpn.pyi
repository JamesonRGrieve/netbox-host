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
from netbox.api.serializers import PrimaryModelSerializer
from vpn.choices import *
_T = TypeVar('_T')

__all__ = ('L2VPNSerializer', 'L2VPNTerminationSerializer')
class L2VPNSerializer(PrimaryModelSerializer):
    type: Any
    import_targets: Any
    export_targets: Any
    tenant: Any
    status: Any
class L2VPNTerminationSerializer(NetBoxModelSerializer):
    l2vpn: Any
    assigned_object_type: Any
    assigned_object: Any
