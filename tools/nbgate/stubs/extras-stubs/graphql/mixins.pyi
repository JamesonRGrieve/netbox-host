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

__all__ = ('ConfigContextMixin', 'ContactsMixin', 'CustomFieldsMixin', 'ImageAttachmentsMixin', 'JournalEntriesMixin', 'TagsMixin')
class ConfigContextMixin:
    @classmethod
    def get_queryset(cls, queryset: Any, info: Any, **kwargs: Any) -> Any: ...
    def config_context(self) -> Any: ...
class CustomFieldsMixin:
    def custom_fields(self) -> Any: ...
class ImageAttachmentsMixin:
    def image_attachments(self) -> Any: ...
class JournalEntriesMixin:
    def journal_entries(self) -> Any: ...
class TagsMixin:
    tags: list[Annotated['TagType', strawberry.lazy('.types')]]
class ContactsMixin:
    contacts: list[Annotated['ContactAssignmentType', strawberry.lazy('tenancy.graphql.types')]]
