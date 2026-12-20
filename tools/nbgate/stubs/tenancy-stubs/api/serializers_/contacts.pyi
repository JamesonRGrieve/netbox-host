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
from netbox.api.serializers import NestedGroupModelSerializer
from netbox.api.serializers import NetBoxModelSerializer
from netbox.api.serializers import OrganizationalModelSerializer
from netbox.api.serializers import PrimaryModelSerializer
_T = TypeVar('_T')

__all__ = ('ContactAssignmentSerializer', 'ContactGroupSerializer', 'ContactRoleSerializer', 'ContactSerializer')
class ContactGroupSerializer(NestedGroupModelSerializer):
    parent: Any
    contact_count: int
class ContactRoleSerializer(OrganizationalModelSerializer):
    ...
class ContactSerializer(PrimaryModelSerializer):
    groups: Any
class ContactAssignmentSerializer(NetBoxModelSerializer):
    object_type: Any
    object: Any
    contact: Any
    role: Any
    priority: Any
