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
from users.api.serializers_.mixins import OwnerMixin
from virtualization.choices import *
_T = TypeVar('_T')

__all__ = ('VMInterfaceSerializer', 'VirtualDiskSerializer', 'VirtualMachineSerializer', 'VirtualMachineTypeSerializer', 'VirtualMachineWithConfigContextSerializer')
class VirtualMachineTypeSerializer(PrimaryModelSerializer):
    default_platform: Any
    virtual_machine_count: int
class VirtualMachineSerializer(PrimaryModelSerializer):
    virtual_machine_type: Any
    status: Any
    start_on_boot: Any
    site: Any
    cluster: Any
    device: Any
    role: Any
    tenant: Any
    platform: Any
    primary_ip: Any
    primary_ip4: Any
    primary_ip6: Any
    config_template: Any
    interface_count: int
    virtual_disk_count: int
class VirtualMachineWithConfigContextSerializer(VirtualMachineSerializer):
    config_context: Any
    def get_config_context(self, obj: Any) -> Any: ...
class VMInterfaceSerializer(OwnerMixin, NetBoxModelSerializer):
    virtual_machine: Any
    parent: Any
    bridge: Any
    mode: Any
    untagged_vlan: Any
    tagged_vlans: Any
    qinq_svlan: Any
    vlan_translation_policy: Any
    vrf: Any
    l2vpn_termination: Any
    count_ipaddresses: int
    count_fhrp_groups: int
    mac_address: str
    primary_mac_address: Any
    mac_addresses: Any
    def validate(self, data: Any) -> Any: ...
class VirtualDiskSerializer(OwnerMixin, NetBoxModelSerializer):
    virtual_machine: Any
