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
from dcim.models.cables import *
from dcim.models.device_component_templates import *
from dcim.models.device_components import *
from dcim.models.devices import *
from dcim.models.modules import *
from dcim.models.power import *
from dcim.models.racks import *
from dcim.models.sites import *
_T = TypeVar('_T')


