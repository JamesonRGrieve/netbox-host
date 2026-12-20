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
from strawberry import ID
from strawberry_django import ComparisonFilterLookup
from strawberry_django import StrFilterLookup
from core.graphql.filter_mixins import ChangeLoggingMixin
from extras.graphql.filter_mixins import CustomFieldsFilterMixin
from extras.graphql.filter_mixins import JournalEntriesFilterMixin
from extras.graphql.filter_mixins import TagsFilterMixin
_T = TypeVar('_T')

__all__ = ('BaseModelFilter', 'ChangeLoggedModelFilter', 'NestedGroupModelFilter', 'NetBoxModelFilter', 'OrganizationalModelFilter', 'PrimaryModelFilter')
class BaseModelFilter:
    id: ComparisonFilterLookup[ID] | None
class ChangeLoggedModelFilter(ChangeLoggingMixin, BaseModelFilter):
    ...
class NetBoxModelFilter(CustomFieldsFilterMixin, JournalEntriesFilterMixin, TagsFilterMixin, ChangeLoggingMixin, BaseModelFilter):
    ...
class NestedGroupModelFilter(NetBoxModelFilter):
    name: StrFilterLookup[str] | None
    slug: StrFilterLookup[str] | None
    description: StrFilterLookup[str] | None
    parent_id: ID | None
class OrganizationalModelFilter(NetBoxModelFilter):
    name: StrFilterLookup[str] | None
    slug: StrFilterLookup[str] | None
    description: StrFilterLookup[str] | None
    comments: StrFilterLookup[str] | None
class PrimaryModelFilter(NetBoxModelFilter):
    description: StrFilterLookup[str] | None
    comments: StrFilterLookup[str] | None
