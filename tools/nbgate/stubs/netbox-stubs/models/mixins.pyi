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
from netbox.choices import *
import users.models
_T = TypeVar('_T')

__all__ = ('DistanceMixin', 'OwnerMixin', 'WeightMixin')
class OwnerMixin(models.Model):
    owner: users.models.Owner | None
    owner_id: int | None
class WeightMixin(models.Model):
    weight: decimal.Decimal | None
    weight_unit: str | None
    def get_weight_unit_display(self) -> str: ...
    _abs_weight: int | None
class DistanceMixin(models.Model):
    distance: decimal.Decimal | None
    distance_unit: str | None
    def get_distance_unit_display(self) -> str: ...
    _abs_distance: decimal.Decimal | None
