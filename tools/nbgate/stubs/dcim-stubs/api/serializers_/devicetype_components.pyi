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
from netbox.api.serializers import ChangeLogMessageSerializer
from netbox.api.serializers import ValidatedModelSerializer
from dcim.api.serializers_.base import PortSerializer
from dcim.choices import *
from dcim.constants import *
from wireless.choices import *
_T = TypeVar('_T')

__all__ = ('ConsolePortTemplateSerializer', 'ConsoleServerPortTemplateSerializer', 'DeviceBayTemplateSerializer', 'FrontPortTemplateSerializer', 'InterfaceTemplateSerializer', 'InventoryItemTemplateSerializer', 'ModuleBayTemplateSerializer', 'PowerOutletTemplateSerializer', 'PowerPortTemplateSerializer', 'RearPortTemplateSerializer')
class ComponentTemplateSerializer(ChangeLogMessageSerializer, ValidatedModelSerializer):
    ...
class ConsolePortTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
    type: Any
class ConsoleServerPortTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
    type: Any
class PowerPortTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
    type: Any
class PowerOutletTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
    type: Any
    power_port: Any
    feed_leg: Any
class InterfaceTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
    type: Any
    bridge: Any
    poe_mode: Any
    poe_type: Any
    rf_role: Any
class RearPortTemplateMappingSerializer(serializers.ModelSerializer):
    position: int
    front_port: Any
class RearPortTemplateSerializer(ComponentTemplateSerializer, PortSerializer):
    device_type: Any
    module_type: Any
    type: Any
    front_ports: Any
class FrontPortTemplateMappingSerializer(serializers.ModelSerializer):
    position: int
    rear_port: Any
class FrontPortTemplateSerializer(ComponentTemplateSerializer, PortSerializer):
    device_type: Any
    module_type: Any
    type: Any
    rear_ports: Any
class ModuleBayTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    module_type: Any
class DeviceBayTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
class InventoryItemTemplateSerializer(ComponentTemplateSerializer):
    device_type: Any
    parent: Any
    role: Any
    manufacturer: Any
    component_type: Any
    component: Any
    _depth: int
