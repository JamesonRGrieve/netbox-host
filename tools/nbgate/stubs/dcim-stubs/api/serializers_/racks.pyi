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
from rest_framework import serializers
from netbox.api.serializers import OrganizationalModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
from dcim.choices import *
from dcim.constants import *
from netbox.choices import *
_T = TypeVar('_T')

__all__ = ('RackElevationDetailFilterSerializer', 'RackGroupSerializer', 'RackReservationSerializer', 'RackRoleSerializer', 'RackSerializer', 'RackTypeSerializer')
class RackGroupSerializer(OrganizationalModelSerializer):
    rack_count: Any
class RackRoleSerializer(OrganizationalModelSerializer):
    rack_count: Any
class RackBaseSerializer(PrimaryModelSerializer):
    form_factor: Any
    width: Any
    outer_unit: Any
    weight_unit: Any
class RackTypeSerializer(RackBaseSerializer):
    manufacturer: Any
    rack_count: int
class RackSerializer(RackBaseSerializer):
    site: Any
    location: Any
    group: Any
    tenant: Any
    status: Any
    airflow: Any
    role: Any
    facility_id: str
    rack_type: Any
    device_count: Any
    powerfeed_count: Any
class RackReservationSerializer(PrimaryModelSerializer):
    rack: Any
    status: Any
    user: Any
    tenant: Any
    unit_count: Any
    def get_unit_count(self, obj: Any) -> Any: ...
class RackElevationDetailFilterSerializer(serializers.Serializer):
    q: str
    face: Any
    render: Any
    unit_width: int
    unit_height: int
    legend_width: int
    margin_width: int
    exclude: int
    expand_devices: bool
    include_images: bool
