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
import dcim.models
import django.contrib.contenttypes.models
import extras.models
_T = TypeVar('_T')

__all__ = ('CachedScopeMixin', 'InterfaceValidationMixin', 'RenderConfigMixin')
class RenderConfigMixin(models.Model):
    config_template: extras.models.ConfigTemplate | None
    config_template_id: int | None
    def get_config_template(self) -> Any: ...
class CachedScopeMixin(models.Model):
    scope_type: django.contrib.contenttypes.models.ContentType | None
    scope_type_id: int | None
    scope_id: int | None
    scope: Any
    scope_id: int
    _location: dcim.models.Location | None
    _location_id: int | None
    _site: dcim.models.Site | None
    _site_id: int | None
    _region: dcim.models.Region | None
    _region_id: int | None
    _site_group: dcim.models.SiteGroup | None
    _site_group_id: int | None
    def cache_related_objects(self) -> None: ...
class InterfaceValidationMixin:
    ...
