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
from dcim.api.serializers_.base import ConnectedEndpointsSerializer
from dcim.api.serializers_.cables import CabledObjectSerializer
from dcim.choices import *
_T = TypeVar('_T')

__all__ = ('PowerFeedSerializer', 'PowerPanelSerializer')
class PowerPanelSerializer(PrimaryModelSerializer):
    site: Any
    location: Any
    powerfeed_count: Any
class PowerFeedSerializer(PrimaryModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    power_panel: Any
    rack: Any
    type: Any
    status: Any
    supply: Any
    phase: Any
    tenant: Any
