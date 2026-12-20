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
import logging
from abc import ABC
from core.models import Job
import core.models
_T = TypeVar('_T')

__all__ = ('AsyncViewJob', 'JobRunner', 'system_job')
def system_job(interval: int) -> Callable[[type[_T]], type[_T]]: ...
class JobLogHandler(logging.Handler):
    def __init__(self, job: Any, *args: Any, **kwargs: Any) -> None: ...
    def emit(self, record: Any) -> None: ...
class JobRunner(ABC):
    def __init__(self, job: Any) -> None: ...
    def run(self, *args: Any, **kwargs: Any) -> Any: ...
    @classmethod
    def handle(cls, job: Any, *args: Any, **kwargs: Any) -> None: ...
    @classmethod
    def get_jobs(cls, instance: Any = ...) -> Any: ...
    @classmethod
    def enqueue(cls, *args: Any, **kwargs: Any) -> Any: ...
    @classmethod
    def enqueue_once(cls, instance: Any = ..., schedule_at: Any = ..., interval: Any = ..., *args: Any, **kwargs: Any) -> Any: ...
    job: core.models.Job
    logger: logging.Logger
    name: ClassVar[str]
class AsyncViewJob(JobRunner):
    def run(self, view_cls: Any, request: Any, **kwargs: Any) -> None: ...
