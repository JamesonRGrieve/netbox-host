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

__all__ = ('ConfigContextFilterMixin', 'CustomFieldsFilterMixin', 'JournalEntriesFilterMixin', 'TagsFilterMixin')
class CustomFieldsFilterMixin:
    custom_field_data: Annotated['JSONFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
class JournalEntriesFilterMixin:
    journal_entries: Annotated['JournalEntryFilter', strawberry.lazy('extras.graphql.filters')] | None
class TagsFilterMixin:
    tags: Annotated['TagFilter', strawberry.lazy('extras.graphql.filters')] | None
class ConfigContextFilterMixin:
    local_context_data: Annotated['JSONFilter', strawberry.lazy('netbox.graphql.filter_lookups')] | None
