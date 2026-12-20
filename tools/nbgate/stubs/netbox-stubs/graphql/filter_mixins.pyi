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
from datetime import datetime
from typing import Annotated
import strawberry
from strawberry_django import BaseFilterLookup
from strawberry_django import DatetimeFilterLookup
from strawberry_django import FilterLookup
from strawberry_django import StrFilterLookup
_T = TypeVar('_T')

__all__ = ('DistanceFilterMixin', 'ImageAttachmentFilterMixin', 'SyncedDataFilterMixin', 'WeightFilterMixin')
T: Any
class ImageAttachmentFilterMixin:
    images: Annotated['ImageAttachmentFilter', strawberry.lazy('extras.graphql.filters')] | None
class WeightFilterMixin:
    weight: FilterLookup[float] | None
    weight_unit: BaseFilterLookup[Annotated['WeightUnitEnum', strawberry.lazy('netbox.graphql.enums')]] | None
class SyncedDataFilterMixin:
    data_source: Annotated['DataSourceFilter', strawberry.lazy('core.graphql.filters')] | None
    data_source_id: FilterLookup[int] | None
    data_file: Annotated['DataFileFilter', strawberry.lazy('core.graphql.filters')] | None
    data_file_id: FilterLookup[int] | None
    data_path: StrFilterLookup[str] | None
    auto_sync_enabled: FilterLookup[bool] | None
    data_synced: DatetimeFilterLookup[datetime] | None
class DistanceFilterMixin:
    distance: FilterLookup[float] | None
    distance_unit: BaseFilterLookup[Annotated['DistanceUnitEnum', strawberry.lazy('netbox.graphql.enums')]] | None
