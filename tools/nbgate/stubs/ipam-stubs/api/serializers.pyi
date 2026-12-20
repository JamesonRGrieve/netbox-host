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
from ipam.api.serializers_.asns import *
from ipam.api.serializers_.fhrpgroups import *
from ipam.api.serializers_.ip import *
from ipam.api.serializers_.roles import *
from ipam.api.serializers_.services import *
from ipam.api.serializers_.vlans import *
from ipam.api.serializers_.vrfs import *
_T = TypeVar('_T')


