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
_T = TypeVar('_T')

__all__ = ('StaticMediaFailureView', 'handler_404', 'handler_500')
class StaticMediaFailureView(View):
    def get(self, request: Any) -> Any: ...
def handler_404(request: Any, exception: Any) -> Any: ...
def handler_500(request: Any, template_name: Any = ...) -> Any: ...
