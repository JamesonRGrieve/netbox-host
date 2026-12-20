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
from vpn.choices import *
_T = TypeVar('_T')

__all__ = ('IKEPolicySerializer', 'IKEProposalSerializer', 'IPSecPolicySerializer', 'IPSecProfileSerializer', 'IPSecProposalSerializer')
class IKEProposalSerializer(PrimaryModelSerializer):
    authentication_method: Any
    encryption_algorithm: Any
    authentication_algorithm: Any
    group: Any
class IKEPolicySerializer(PrimaryModelSerializer):
    version: Any
    mode: Any
    proposals: Any
class IPSecProposalSerializer(PrimaryModelSerializer):
    encryption_algorithm: Any
    authentication_algorithm: Any
class IPSecPolicySerializer(PrimaryModelSerializer):
    proposals: Any
    pfs_group: Any
class IPSecProfileSerializer(PrimaryModelSerializer):
    mode: Any
    ike_policy: Any
    ipsec_policy: Any
