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
from netbox.api.serializers import OrganizationalModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
from ipam.choices import *
_T = TypeVar('_T')

__all__ = ('AvailableVLANSerializer', 'CreateAvailableVLANSerializer', 'VLANGroupSerializer', 'VLANSerializer', 'VLANTranslationPolicySerializer', 'VLANTranslationRuleSerializer')
class VLANGroupSerializer(OrganizationalModelSerializer):
    scope_type: Any
    scope_id: int
    scope: Any
    vid_ranges: Any
    total_vlan_ids: int
    utilization: str
    tenant: Any
    vlan_count: Any
class VLANSerializer(PrimaryModelSerializer):
    site: Any
    group: Any
    tenant: Any
    status: Any
    role: Any
    qinq_role: Any
    qinq_svlan: Any
    l2vpn_termination: Any
    prefix_count: Any
class AvailableVLANSerializer(serializers.Serializer):
    vid: int
    group: Any
    def to_representation(self, instance: Any) -> Any: ...
class CreateAvailableVLANSerializer(NetBoxModelSerializer):
    site: Any
    tenant: Any
    status: Any
    role: Any
    def validate(self, data: Any) -> Any: ...
class VLANTranslationRuleSerializer(NetBoxModelSerializer):
    ...
class VLANTranslationPolicySerializer(PrimaryModelSerializer):
    rules: Any
