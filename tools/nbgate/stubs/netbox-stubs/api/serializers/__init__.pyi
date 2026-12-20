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
from netbox.api.serializers.base import *
from netbox.api.serializers.features import *
from netbox.api.serializers.generic import *
from netbox.api.serializers.nested import *
from netbox.api.serializers.bulk import *
from netbox.api.serializers.models import *
_T = TypeVar('_T')


