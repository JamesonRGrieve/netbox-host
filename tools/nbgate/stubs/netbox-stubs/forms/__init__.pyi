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
from netbox.forms.bulk_edit import *
from netbox.forms.bulk_import import *
from netbox.forms.bulk_rename import *
from netbox.forms.filtersets import *
from netbox.forms.model_forms import *
from netbox.forms.search import *
_T = TypeVar('_T')


