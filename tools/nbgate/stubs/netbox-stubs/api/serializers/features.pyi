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
from netbox.api.serializers.base import ValidatedModelSerializer
_T = TypeVar('_T')

__all__ = ('ChangeLogMessageSerializer', 'CustomFieldModelSerializer', 'NetBoxModelSerializer', 'TaggableModelSerializer')
class CustomFieldModelSerializer(serializers.Serializer):
    custom_fields: Any
    @classmethod
    def many_init(cls, *args: Any, **kwargs: Any) -> Any: ...
class TaggableModelSerializer(serializers.Serializer):
    tags: Any
    add_tags: Any
    remove_tags: Any
    def to_internal_value(self, data: Any) -> Any: ...
    def validate(self, data: Any) -> Any: ...
    def create(self, validated_data: Any) -> Any: ...
    def update(self, instance: Any, validated_data: Any) -> Any: ...
    def _save_tags(self, instance: Any, tags: Any) -> Any: ...
class ChangeLogMessageSerializer(serializers.Serializer):
    changelog_message: str
    def to_internal_value(self, data: Any) -> Any: ...
class NetBoxModelSerializer(ChangeLogMessageSerializer, TaggableModelSerializer, CustomFieldModelSerializer, ValidatedModelSerializer):
    ...
