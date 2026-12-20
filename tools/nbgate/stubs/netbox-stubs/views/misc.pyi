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
from utilities.views import ConditionalLoginRequiredMixin
from utilities.views import TokenConditionalLoginRequiredMixin
_T = TypeVar('_T')

__all__ = ('HomeView', 'MediaView', 'SearchView')
logger: Any
Link: Any
class HomeView(ConditionalLoginRequiredMixin, View):
    template_name: str
    def get(self, request: Any) -> Any: ...
class SearchView(ConditionalLoginRequiredMixin, View):
    def get(self, request: Any) -> Any: ...
class MediaView(TokenConditionalLoginRequiredMixin, View):
    def get(self, request: Any, path: Any) -> Any: ...
