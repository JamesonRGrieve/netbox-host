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
from django.views.generic import View
from utilities.views import ObjectPermissionRequiredMixin
_T = TypeVar('_T')

__all__ = ('BaseMultiObjectView', 'BaseObjectView')
class BaseObjectView(ObjectPermissionRequiredMixin, View):
    queryset: Any
    template_name: Any
    def dispatch(self, request: Any, *args: Any, **kwargs: Any) -> Any: ...
    def get_queryset(self, request: Any) -> Any: ...
    def get_object(self, **kwargs: Any) -> Any: ...
    def get_extra_context(self, request: Any, instance: Any) -> Any: ...
class BaseMultiObjectView(ObjectPermissionRequiredMixin, View):
    queryset: Any
    table: Any
    template_name: Any
    def dispatch(self, request: Any, *args: Any, **kwargs: Any) -> Any: ...
    def get_queryset(self, request: Any) -> Any: ...
    def get_extra_context(self, request: Any) -> Any: ...
