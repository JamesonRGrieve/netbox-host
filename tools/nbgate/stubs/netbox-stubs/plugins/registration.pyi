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

__all__ = ('register_graphql_schema', 'register_menu', 'register_menu_items', 'register_template_extensions', 'register_user_preferences')
def register_template_extensions(class_list: Any) -> None: ...
def register_menu(menu: Any) -> None: ...
def register_menu_items(section_name: Any, class_list: Any) -> None: ...
def register_graphql_schema(graphql_schema: Any) -> None: ...
def register_user_preferences(plugin_name: Any, preferences: Any) -> None: ...
