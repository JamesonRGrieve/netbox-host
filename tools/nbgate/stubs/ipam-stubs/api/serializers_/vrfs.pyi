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
_T = TypeVar('_T')

__all__ = ('RouteTargetSerializer', 'VRFSerializer')
class RouteTargetSerializer(PrimaryModelSerializer):
    tenant: Any
class VRFSerializer(PrimaryModelSerializer):
    tenant: Any
    import_targets: Any
    export_targets: Any
    ipaddress_count: Any
    prefix_count: Any
