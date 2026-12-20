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
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import View
from utilities.views import ConditionalLoginRequiredMixin
from utilities.views import GetReturnURLMixin
from netbox.views.generic.base import BaseMultiObjectView
from netbox.views.generic.object_views import ObjectChildrenView
_T = TypeVar('_T')

__all__ = ('BulkSyncDataView', 'ObjectChangeLogView', 'ObjectContactsView', 'ObjectImageAttachmentsView', 'ObjectJobsView', 'ObjectJournalView', 'ObjectSyncDataView')
class ObjectChangeLogView(ConditionalLoginRequiredMixin, View):
    base_template: Any
    tab: Any
    def get(self, request: Any, model: Any, **kwargs: Any) -> Any: ...
class ObjectImageAttachmentsView(ConditionalLoginRequiredMixin, View):
    base_template: Any
    tab: Any
    def get(self, request: Any, model: Any, **kwargs: Any) -> Any: ...
class ObjectJournalView(ConditionalLoginRequiredMixin, View):
    base_template: Any
    tab: Any
    def get(self, request: Any, model: Any, **kwargs: Any) -> Any: ...
class ObjectJobsView(ConditionalLoginRequiredMixin, View):
    base_template: Any
    tab: Any
    def get_object(self, request: Any, **kwargs: Any) -> Any: ...
    def get_jobs(self, instance: Any) -> Any: ...
    def get(self, request: Any, model: Any, **kwargs: Any) -> Any: ...
class ObjectSyncDataView(LoginRequiredMixin, View):
    def post(self, request: Any, model: Any, **kwargs: Any) -> Any: ...
class BulkSyncDataView(GetReturnURLMixin, BaseMultiObjectView):
    def get_required_permission(self) -> Any: ...
    def post(self, request: Any) -> Any: ...
class ObjectContactsView(ObjectChildrenView):
    child_model: Any
    table: Any
    filterset: Any
    filterset_form: Any
    template_name: str
    tab: Any
    def dispatch(self, request: Any, *args: Any, **kwargs: Any) -> Any: ...
    def get_children(self, request: Any, parent: Any) -> Any: ...
