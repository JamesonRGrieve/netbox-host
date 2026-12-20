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
from utilities.choices import ChoiceSet
_T = TypeVar('_T')

class IPAddressFamilyChoices(ChoiceSet):
    FAMILY_4: int
    FAMILY_6: int
    CHOICES: Any
class PrefixStatusChoices(ChoiceSet):
    key: str
    STATUS_CONTAINER: str
    STATUS_ACTIVE: str
    STATUS_RESERVED: str
    STATUS_DEPRECATED: str
    CHOICES: Any
class IPRangeStatusChoices(ChoiceSet):
    key: str
    STATUS_ACTIVE: str
    STATUS_RESERVED: str
    STATUS_DEPRECATED: str
    CHOICES: Any
class IPAddressStatusChoices(ChoiceSet):
    key: str
    STATUS_ACTIVE: str
    STATUS_RESERVED: str
    STATUS_DEPRECATED: str
    STATUS_DHCP: str
    STATUS_SLAAC: str
    CHOICES: Any
class IPAddressRoleChoices(ChoiceSet):
    ROLE_LOOPBACK: str
    ROLE_SECONDARY: str
    ROLE_ANYCAST: str
    ROLE_VIP: str
    ROLE_VRRP: str
    ROLE_HSRP: str
    ROLE_GLBP: str
    ROLE_CARP: str
    CHOICES: Any
class FHRPGroupProtocolChoices(ChoiceSet):
    PROTOCOL_VRRP2: str
    PROTOCOL_VRRP3: str
    PROTOCOL_HSRP: str
    PROTOCOL_GLBP: str
    PROTOCOL_CARP: str
    PROTOCOL_CLUSTERXL: str
    PROTOCOL_OTHER: str
    CHOICES: Any
class FHRPGroupAuthTypeChoices(ChoiceSet):
    AUTHENTICATION_PLAINTEXT: str
    AUTHENTICATION_MD5: str
    CHOICES: Any
class VLANStatusChoices(ChoiceSet):
    key: str
    STATUS_ACTIVE: str
    STATUS_RESERVED: str
    STATUS_DEPRECATED: str
    CHOICES: Any
class VLANQinQRoleChoices(ChoiceSet):
    ROLE_SERVICE: str
    ROLE_CUSTOMER: str
    CHOICES: Any
class ServiceProtocolChoices(ChoiceSet):
    PROTOCOL_TCP: str
    PROTOCOL_UDP: str
    PROTOCOL_SCTP: str
    CHOICES: Any
