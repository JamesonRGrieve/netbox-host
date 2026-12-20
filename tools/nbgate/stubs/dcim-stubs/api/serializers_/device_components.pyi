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
from netbox.api.serializers import NetBoxModelSerializer
from users.api.serializers_.mixins import OwnerMixin
from dcim.api.serializers_.base import ConnectedEndpointsSerializer
from dcim.api.serializers_.base import PortSerializer
from dcim.api.serializers_.cables import CabledObjectSerializer
from dcim.choices import *
from dcim.constants import *
from wireless.choices import *
_T = TypeVar('_T')

__all__ = ('ConsolePortSerializer', 'ConsoleServerPortSerializer', 'DeviceBaySerializer', 'FrontPortSerializer', 'InterfaceSerializer', 'InventoryItemSerializer', 'ModuleBaySerializer', 'PowerOutletSerializer', 'PowerPortSerializer', 'RearPortSerializer')
class ConsoleServerPortSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    device: Any
    module: Any
    type: Any
    speed: Any
class ConsolePortSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    device: Any
    module: Any
    type: Any
    speed: Any
class PowerPortSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    device: Any
    module: Any
    type: Any
class PowerOutletSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    device: Any
    module: Any
    type: Any
    power_port: Any
    feed_leg: Any
    status: Any
class InterfaceSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, ConnectedEndpointsSerializer):
    device: Any
    vdcs: Any
    module: Any
    type: Any
    parent: Any
    bridge: Any
    bridge_interfaces: Any
    lag: Any
    mode: Any
    duplex: Any
    rf_role: Any
    rf_channel: Any
    poe_mode: Any
    poe_type: Any
    untagged_vlan: Any
    tagged_vlans: Any
    qinq_svlan: Any
    vlan_translation_policy: Any
    vrf: Any
    l2vpn_termination: Any
    wireless_link: Any
    wireless_lans: Any
    count_ipaddresses: int
    count_fhrp_groups: int
    mac_address: str
    primary_mac_address: Any
    mac_addresses: Any
    wwn: str
    def validate(self, data: Any) -> Any: ...
class RearPortMappingSerializer(serializers.ModelSerializer):
    position: int
    front_port: Any
class RearPortSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, PortSerializer):
    device: Any
    module: Any
    type: Any
    front_ports: Any
class FrontPortMappingSerializer(serializers.ModelSerializer):
    position: int
    rear_port: Any
class FrontPortSerializer(OwnerMixin, NetBoxModelSerializer, CabledObjectSerializer, PortSerializer):
    device: Any
    module: Any
    type: Any
    rear_ports: Any
class ModuleBaySerializer(OwnerMixin, NetBoxModelSerializer):
    device: Any
    module: Any
    installed_module: Any
    _occupied: bool
class DeviceBaySerializer(OwnerMixin, NetBoxModelSerializer):
    device: Any
    installed_device: Any
    _occupied: bool
class InventoryItemSerializer(OwnerMixin, NetBoxModelSerializer):
    device: Any
    parent: Any
    role: Any
    manufacturer: Any
    component_type: Any
    component: Any
    _depth: int
    status: Any
