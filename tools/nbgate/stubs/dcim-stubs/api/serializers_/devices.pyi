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
import decimal
from netbox.api.serializers import PrimaryModelSerializer
from dcim.choices import *
from dcim.api.serializers_.devicetypes import *
_T = TypeVar('_T')

__all__ = ('DeviceSerializer', 'DeviceWithConfigContextSerializer', 'MACAddressSerializer', 'ModuleSerializer', 'VirtualDeviceContextSerializer')
class DeviceSerializer(PrimaryModelSerializer):
    device_type: Any
    role: Any
    tenant: Any
    platform: Any
    site: Any
    location: Any
    rack: Any
    face: Any
    position: decimal.Decimal
    status: Any
    airflow: Any
    primary_ip: Any
    primary_ip4: Any
    primary_ip6: Any
    oob_ip: Any
    parent_device: Any
    cluster: Any
    virtual_chassis: Any
    vc_position: int
    config_template: Any
    console_port_count: int
    console_server_port_count: int
    power_port_count: int
    power_outlet_count: int
    interface_count: int
    front_port_count: int
    rear_port_count: int
    device_bay_count: int
    module_bay_count: int
    inventory_item_count: int
    def get_parent_device(self, obj: Any) -> Any: ...
class DeviceWithConfigContextSerializer(DeviceSerializer):
    config_context: Any
    def get_config_context(self, obj: Any) -> Any: ...
class VirtualDeviceContextSerializer(PrimaryModelSerializer):
    device: Any
    identifier: int
    tenant: Any
    primary_ip: Any
    primary_ip4: Any
    primary_ip6: Any
    status: Any
    interface_count: Any
class ModuleSerializer(PrimaryModelSerializer):
    device: Any
    module_bay: Any
    module_type: Any
    status: Any
    replicate_components: bool
    adopt_components: bool
    def validate(self, data: Any) -> Any: ...
    def create(self, validated_data: Any) -> Any: ...
class MACAddressSerializer(PrimaryModelSerializer):
    assigned_object_type: Any
    assigned_object: Any
