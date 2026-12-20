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
from django.core.paginator import Paginator
_T = TypeVar('_T')

class LazyPaginator(Paginator):
    look_ahead: int
    def __init__(self, object_list: Any, per_page: Any, look_ahead: Any = ..., **kwargs: Any) -> None: ...
    def validate_number(self, number: Any) -> Any: ...
    def page(self, number: Any) -> Any: ...
    def is_last_page(self, number: Any) -> Any: ...
    def _get_count(self) -> Any: ...
    count: Any
    def _get_num_pages(self) -> Any: ...
    num_pages: Any
    def _get_page_range(self) -> Any: ...
    page_range: Any
