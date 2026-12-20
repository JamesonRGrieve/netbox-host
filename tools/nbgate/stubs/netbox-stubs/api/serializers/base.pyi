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
from rest_framework import serializers
_T = TypeVar('_T')

__all__ = ('BaseModelSerializer', 'ValidatedModelSerializer')
class BaseModelSerializer(serializers.ModelSerializer):
    url: Any
    display_url: Any
    display: Any
    def __init__(self, *args: Any, nested: Any = ..., fields: Any = ..., omit: Any = ..., **kwargs: Any) -> None: ...
    def to_internal_value(self, data: Any) -> Any: ...
    @property
    def fields(self) -> Any: ...
    def get_display(self, obj: Any) -> Any: ...
class ValidatedModelSerializer(BaseModelSerializer):
    def get_unique_together_constraints(self, model: Any) -> Any: ...
    def validate(self, data: Any) -> Any: ...
