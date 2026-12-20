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
from django.apps import AppConfig
from packaging import version
from netbox.plugins.navigation import *
from netbox.plugins.registration import *
from netbox.plugins.templates import *
from netbox.plugins.utils import *
_T = TypeVar('_T')

DEFAULT_RESOURCE_PATHS: dict[str, Any]
class PluginConfig(AppConfig):
    author: str
    author_email: str
    description: str
    version: str
    release_track: str
    base_url: Any
    min_version: Any
    max_version: Any
    default_settings: Any
    required_settings: Any
    middleware: Any
    queues: Any
    django_apps: Any
    search_indexes: Any
    data_backends: Any
    graphql_schema: Any
    menu: Any
    menu_items: Any
    template_extensions: Any
    user_preferences: Any
    events_pipeline: Any
    def _load_resource(self, name: Any) -> Any: ...
    def ready(self) -> None: ...
    @classmethod
    def validate(cls, user_config: Any, netbox_version: Any) -> None: ...
    verbose_name: str
