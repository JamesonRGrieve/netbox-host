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
from core.models import ManagedFile
from netbox.models.features import EventRulesMixin
from netbox.models.features import JobsMixin
from extras.models.mixins import PythonModuleMixin
import extras.models
import extras.models.scripts
_T = TypeVar('_T')

__all__ = ('Script', 'ScriptModule')
logger: Any
class Script(EventRulesMixin, JobsMixin):
    name: str
    module: extras.models.ScriptModule
    module_id: int
    is_executable: bool
    events: RestrictedRelatedManager[extras.models.EventRule]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def result(self) -> Any: ...
    @property
    def python_class(self) -> Any: ...
class ScriptModuleManager(RestrictedManager[ScriptModule]):
    def get_queryset(self) -> Any: ...
class ScriptModule(PythonModuleMixin, JobsMixin, ManagedFile):
    objects: ClassVar[ScriptModuleManager]
    error: Any
    event_rules: RestrictedRelatedManager[extras.models.EventRule]
    def get_absolute_url(self) -> str: ...
    def __str__(self) -> str: ...
    @property
    def ordered_scripts(self) -> Any: ...
    @property
    def module_scripts(self) -> Any: ...
    def sync_classes(self) -> None: ...
    def sync_data(self) -> None: ...
    scripts: RestrictedRelatedManager[extras.models.scripts.Script]
