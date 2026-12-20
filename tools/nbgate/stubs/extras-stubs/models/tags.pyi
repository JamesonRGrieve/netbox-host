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
from django.utils.text import slugify
from taggit.models import GenericTaggedItemBase
from taggit.models import TagBase
from netbox.models import ChangeLoggedModel
from netbox.models.features import CloningMixin
from netbox.models.features import ExportTemplatesMixin
from netbox.models.mixins import OwnerMixin
import django.contrib.contenttypes.models
_T = TypeVar('_T')

__all__ = ('Tag', 'TaggedItem')
class Tag(CloningMixin, ExportTemplatesMixin, OwnerMixin, ChangeLoggedModel, TagBase):
    id: int
    color: str
    description: str
    object_types: RestrictedManyToManyManager[django.contrib.contenttypes.models.ContentType]
    weight: int
    clone_fields: tuple[str, ...]
    def get_absolute_url(self) -> str: ...
    @property
    def docs_url(self) -> Any: ...
    def slugify(self, tag: Any, i: Any = ...) -> Any: ...
class TaggedItem(GenericTaggedItemBase):
    tag: Tag
    tag_id: int
    _netbox_private: bool
