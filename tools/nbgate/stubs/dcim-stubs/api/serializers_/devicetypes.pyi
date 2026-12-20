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
from netbox.choices import *
_T = TypeVar('_T')

__all__ = ('DeviceTypeSerializer', 'ModuleTypeProfileSerializer', 'ModuleTypeSerializer')
class DeviceTypeSerializer(PrimaryModelSerializer):
    manufacturer: Any
    default_platform: Any
    u_height: decimal.Decimal
    subdevice_role: Any
    airflow: Any
    weight_unit: Any
    front_image: Any
    rear_image: Any
    console_port_template_count: int
    console_server_port_template_count: int
    power_port_template_count: int
    power_outlet_template_count: int
    interface_template_count: int
    front_port_template_count: int
    rear_port_template_count: int
    device_bay_template_count: int
    module_bay_template_count: int
    inventory_item_template_count: int
    device_count: int
class ModuleTypeProfileSerializer(PrimaryModelSerializer):
    ...
class ModuleTypeSerializer(PrimaryModelSerializer):
    profile: Any
    manufacturer: Any
    weight_unit: Any
    airflow: Any
    attributes: Any
    module_count: int
