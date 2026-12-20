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
from typing import Annotated
import strawberry
_T = TypeVar('_T')

__all__ = ('IPAddressesMixin', 'VLANGroupsMixin')
class IPAddressesMixin:
    ip_addresses: list[Annotated['IPAddressType', strawberry.lazy('ipam.graphql.types')]]
class VLANGroupsMixin:
    vlan_groups: list[Annotated['VLANGroupType', strawberry.lazy('ipam.graphql.types')]]
