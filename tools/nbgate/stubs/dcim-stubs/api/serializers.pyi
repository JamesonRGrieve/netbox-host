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
from dcim.api.serializers_.cables import *
from dcim.api.serializers_.device_components import *
from dcim.api.serializers_.devices import *
from dcim.api.serializers_.devicetype_components import *
from dcim.api.serializers_.devicetypes import *
from dcim.api.serializers_.manufacturers import *
from dcim.api.serializers_.platforms import *
from dcim.api.serializers_.power import *
from dcim.api.serializers_.racks import *
from dcim.api.serializers_.rackunits import *
from dcim.api.serializers_.roles import *
from dcim.api.serializers_.sites import *
from dcim.api.serializers_.virtualchassis import *
_T = TypeVar('_T')


