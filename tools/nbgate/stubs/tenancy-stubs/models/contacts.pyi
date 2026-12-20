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
from netbox.models import ChangeLoggedModel
from netbox.models import NestedGroupModel
from netbox.models import OrganizationalModel
from netbox.models import PrimaryModel
from netbox.models.features import CustomFieldsMixin
from netbox.models.features import ExportTemplatesMixin
from netbox.models.features import TagsMixin
from utilities.mptt import TreeManager
from tenancy.choices import *
import django.contrib.contenttypes.models
import tenancy.models
import tenancy.models.contacts
_T = TypeVar('_T')

__all__ = ('Contact', 'ContactAssignment', 'ContactGroup', 'ContactRole')
class ContactGroupManager(TreeManager):
    def annotate_contacts(self) -> Any: ...
class ContactGroup(NestedGroupModel):
    contacts: RestrictedRelatedManager[tenancy.models.contacts.Contact]
class ContactRole(OrganizationalModel):
    assignments: RestrictedRelatedManager[tenancy.models.contacts.ContactAssignment]
class Contact(PrimaryModel):
    groups: RestrictedManyToManyManager[tenancy.models.ContactGroup]
    name: str
    title: str
    phone: str
    email: str
    address: str
    link: str
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    assignments: RestrictedRelatedManager[tenancy.models.contacts.ContactAssignment]
class ContactAssignment(CustomFieldsMixin, ExportTemplatesMixin, TagsMixin, ChangeLoggedModel):
    object_type: django.contrib.contenttypes.models.ContentType
    object_type_id: int
    object_id: int
    object: Any
    object_id: int
    contact: tenancy.models.Contact
    contact_id: int
    role: tenancy.models.ContactRole
    role_id: int
    priority: str | None
    def get_priority_display(self) -> str: ...
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    def to_objectchange(self, action: Any) -> Any: ...
