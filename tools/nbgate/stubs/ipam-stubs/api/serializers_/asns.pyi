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
_T = TypeVar('_T')

__all__ = ('ASNRangeSerializer', 'ASNSerializer', 'ASNSiteSerializer', 'AvailableASNSerializer', 'RIRSerializer')
class RIRSerializer(OrganizationalModelSerializer):
    aggregate_count: Any
class ASNRangeSerializer(OrganizationalModelSerializer):
    rir: Any
    tenant: Any
    asn_count: int
class ASNSiteSerializer(PrimaryModelSerializer):
    ...
class ASNSerializer(PrimaryModelSerializer):
    rir: Any
    role: Any
    tenant: Any
    sites: Any
    site_count: Any
    provider_count: Any
class AvailableASNSerializer(serializers.Serializer):
    asn: int
    description: str
    def to_representation(self, asn: Any) -> Any: ...
