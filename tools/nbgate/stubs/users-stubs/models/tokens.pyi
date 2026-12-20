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
from netaddr import IPNetwork
import users.models
_T = TypeVar('_T')

__all__ = ('Token',)
class Token(models.Model):
    _token: Any
    version: int
    def get_version_display(self) -> str: ...
    user: users.models.User
    user_id: int
    description: str
    created: datetime.datetime
    expires: datetime.datetime | None
    last_used: datetime.datetime | None
    enabled: bool
    write_enabled: bool
    plaintext: str | None
    key: str | None
    pepper_id: int | None
    hmac_digest: str | None
    allowed_ips: list[netaddr.IPNetwork] | None
    def __str__(self) -> str: ...
    def get_absolute_url(self) -> str: ...
    @property
    def v1(self) -> Any: ...
    @property
    def v2(self) -> Any: ...
    @property
    def partial(self) -> Any: ...
    @property
    def token(self) -> Any: ...
    @token.setter
    def token(self, value: Any) -> None: ...
    @property
    def is_expired(self) -> Any: ...
    @property
    def is_active(self) -> Any: ...
    def get_auth_header_prefix(self) -> Any: ...
    @classmethod
    def generate_key(cls) -> Any: ...
    @staticmethod
    def generate(length: Any = ...) -> Any: ...
    def update_digest(self) -> None: ...
    def validate(self, token: Any) -> Any: ...
    def validate_client_ip(self, client_ip: Any) -> Any: ...
