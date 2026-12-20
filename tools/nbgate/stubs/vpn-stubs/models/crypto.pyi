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
from netbox.models import PrimaryModel
from vpn.choices import *
import vpn.models
import vpn.models.crypto
import vpn.models.tunnels
_T = TypeVar('_T')

__all__ = ('IKEPolicy', 'IKEProposal', 'IPSecPolicy', 'IPSecProfile', 'IPSecProposal')
class IKEProposal(PrimaryModel):
    name: str
    authentication_method: str
    def get_authentication_method_display(self) -> str: ...
    encryption_algorithm: str
    def get_encryption_algorithm_display(self) -> str: ...
    authentication_algorithm: str | None
    def get_authentication_algorithm_display(self) -> str: ...
    group: int
    def get_group_display(self) -> str: ...
    sa_lifetime: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    ike_policies: RestrictedRelatedManager[vpn.models.crypto.IKEPolicy]
class IKEPolicy(PrimaryModel):
    name: str
    version: int
    def get_version_display(self) -> str: ...
    mode: str | None
    def get_mode_display(self) -> str: ...
    proposals: RestrictedManyToManyManager[vpn.models.IKEProposal]
    preshared_key: str
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    ipsec_profiles: RestrictedRelatedManager[vpn.models.crypto.IPSecProfile]
class IPSecProposal(PrimaryModel):
    name: str
    encryption_algorithm: str | None
    def get_encryption_algorithm_display(self) -> str: ...
    authentication_algorithm: str | None
    def get_authentication_algorithm_display(self) -> str: ...
    sa_lifetime_seconds: int | None
    sa_lifetime_data: int | None
    clone_fields: tuple[str, ...]
    def __str__(self) -> str: ...
    ipsec_policies: RestrictedRelatedManager[vpn.models.crypto.IPSecPolicy]
class IPSecPolicy(PrimaryModel):
    name: str
    proposals: RestrictedManyToManyManager[vpn.models.IPSecProposal]
    pfs_group: int | None
    def get_pfs_group_display(self) -> str: ...
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    ipsec_profiles: RestrictedRelatedManager[vpn.models.crypto.IPSecProfile]
class IPSecProfile(PrimaryModel):
    name: str
    mode: str
    def get_mode_display(self) -> str: ...
    ike_policy: vpn.models.IKEPolicy
    ike_policy_id: int
    ipsec_policy: vpn.models.IPSecPolicy
    ipsec_policy_id: int
    clone_fields: tuple[str, ...]
    prerequisite_models: tuple[str, ...]
    def __str__(self) -> str: ...
    tunnels: RestrictedRelatedManager[vpn.models.tunnels.Tunnel]
