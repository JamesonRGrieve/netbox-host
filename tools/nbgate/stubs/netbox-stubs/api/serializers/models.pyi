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
from users.api.serializers_.mixins import OwnerMixin
from netbox.api.serializers.features import NetBoxModelSerializer
_T = TypeVar('_T')

__all__ = ('NestedGroupModelSerializer', 'OrganizationalModelSerializer', 'PrimaryModelSerializer')
class PrimaryModelSerializer(OwnerMixin, NetBoxModelSerializer):
    ...
class NestedGroupModelSerializer(OwnerMixin, NetBoxModelSerializer):
    _depth: int
class OrganizationalModelSerializer(OwnerMixin, NetBoxModelSerializer):
    ...
