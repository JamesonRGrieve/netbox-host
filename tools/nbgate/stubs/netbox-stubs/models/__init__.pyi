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
from mptt.models import MPTTModel
from netbox.models.mixins import OwnerMixin as OwnerMixin
from netbox.models.features import *
import netbox.models
_T = TypeVar('_T')

__all__ = ('AdminModel', 'ChangeLoggedModel', 'NestedGroupModel', 'NetBoxModel', 'OrganizationalModel', 'PrimaryModel')
class NetBoxFeatureSet(BookmarksMixin, ChangeLoggingMixin, CloningMixin, CustomFieldsMixin, CustomLinksMixin, CustomValidationMixin, ExportTemplatesMixin, JournalingMixin, NotificationsMixin, TagsMixin, EventRulesMixin):
    @property
    def docs_url(self) -> Any: ...
    def get_absolute_url(self) -> str: ...
class BaseModel(models.Model):
    objects: ClassVar[_RestrictedManagerAccessor]
    def _coerce_nullable_unique_chars(self) -> None: ...
class ChangeLoggedModel(ChangeLoggingMixin, CustomValidationMixin, EventRulesMixin, BaseModel):
    ...
class NetBoxModel(NetBoxFeatureSet, BaseModel):
    Meta: type[object]
class PrimaryModel(OwnerMixin, NetBoxModel):
    description: str
    comments: str
class NestedGroupModel(OwnerMixin, NetBoxModel, MPTTModel):
    parent: NestedGroupModel | None
    parent_id: int | None
    name: str
    slug: str
    description: str
    comments: str
    objects: ClassVar[_TreeManagerAccessor]
    def __str__(self) -> str: ...
    children: RestrictedRelatedManager[netbox.models.NestedGroupModel]
class OrganizationalModel(OwnerMixin, NetBoxModel):
    name: str
    slug: str
    description: str
    comments: str
    def __str__(self) -> str: ...
class AdminModel(BookmarksMixin, CloningMixin, CustomLinksMixin, CustomValidationMixin, EventRulesMixin, ExportTemplatesMixin, NotificationsMixin, BaseModel):
    description: str
