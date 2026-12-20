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
from core.graphql.mixins import ChangelogMixin
from extras.graphql.mixins import CustomFieldsMixin
from extras.graphql.mixins import JournalEntriesMixin
from extras.graphql.mixins import TagsMixin
from users.graphql.mixins import OwnerMixin
_T = TypeVar('_T')

__all__ = ('BaseObjectType', 'ContentTypeType', 'NestedGroupObjectType', 'NetBoxObjectType', 'ObjectType', 'OrganizationalObjectType', 'PrimaryObjectType')
class BaseObjectType:
    @classmethod
    def get_queryset(cls, queryset: Any, info: Any, **kwargs: Any) -> Any: ...
    def display(self) -> Any: ...
    def class_type(self) -> Any: ...
class ObjectType(ChangelogMixin, BaseObjectType):
    ...
class PrimaryObjectType(ChangelogMixin, CustomFieldsMixin, JournalEntriesMixin, TagsMixin, OwnerMixin, BaseObjectType):
    ...
class OrganizationalObjectType(ChangelogMixin, CustomFieldsMixin, JournalEntriesMixin, TagsMixin, OwnerMixin, BaseObjectType):
    ...
class NestedGroupObjectType(ChangelogMixin, CustomFieldsMixin, JournalEntriesMixin, TagsMixin, OwnerMixin, BaseObjectType):
    ...
class NetBoxObjectType(ChangelogMixin, CustomFieldsMixin, JournalEntriesMixin, TagsMixin, BaseObjectType):
    ...
class ContentTypeType:
    ...
class ObjectTypeType:
    ...
