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
_T = TypeVar('_T')

__all__ = ('PluginMenu', 'PluginMenuButton', 'PluginMenuItem')
class PluginMenu:
    icon_class: str
    def __init__(self, label: Any, groups: Any, icon_class: Any = ...) -> None: ...
    @property
    def name(self) -> Any: ...
class PluginMenuItem:
    _url: Any
    def __init__(self, link: Any, link_text: Any, auth_required: Any = ..., staff_only: Any = ..., permissions: Any = ..., buttons: Any = ...) -> None: ...
    @property
    def url(self) -> Any: ...
    @url.setter
    def url(self, value: Any) -> None: ...
class PluginMenuButton:
    color: Any
    _url: Any
    def __init__(self, link: Any, title: Any, icon_class: Any, color: Any = ..., permissions: Any = ...) -> None: ...
    @property
    def url(self) -> Any: ...
    @url.setter
    def url(self, value: Any) -> None: ...
