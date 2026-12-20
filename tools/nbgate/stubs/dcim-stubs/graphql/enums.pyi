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
from dcim.choices import *
_T = TypeVar('_T')

__all__ = ('CableEndEnum', 'CableLengthUnitEnum', 'CableTypeEnum', 'ConsolePortSpeedEnum', 'ConsolePortTypeEnum', 'DeviceAirflowEnum', 'DeviceFaceEnum', 'DeviceStatusEnum', 'InterfaceDuplexEnum', 'InterfaceKindEnum', 'InterfaceModeEnum', 'InterfacePoEModeEnum', 'InterfacePoETypeEnum', 'InterfaceTypeEnum', 'InventoryItemStatusEnum', 'LinkStatusEnum', 'LocationStatusEnum', 'ModuleAirflowEnum', 'ModuleStatusEnum', 'PortTypeEnum', 'PowerFeedPhaseEnum', 'PowerFeedStatusEnum', 'PowerFeedSupplyEnum', 'PowerFeedTypeEnum', 'PowerOutletFeedLegEnum', 'PowerOutletStatusEnum', 'PowerOutletTypeEnum', 'PowerPortTypeEnum', 'RackAirflowEnum', 'RackDimensionUnitEnum', 'RackFormFactorEnum', 'RackReservationStatusEnum', 'RackStatusEnum', 'RackWidthEnum', 'SiteStatusEnum', 'SubdeviceRoleEnum', 'VirtualDeviceContextStatusEnum')
CableEndEnum: Any
CableLengthUnitEnum: Any
CableTypeEnum: Any
ConsolePortSpeedEnum: Any
ConsolePortTypeEnum: Any
DeviceAirflowEnum: Any
DeviceFaceEnum: Any
DeviceStatusEnum: Any
InterfaceDuplexEnum: Any
InterfaceKindEnum: Any
InterfaceModeEnum: Any
InterfacePoEModeEnum: Any
InterfacePoETypeEnum: Any
InterfaceTypeEnum: Any
InventoryItemStatusEnum: Any
LinkStatusEnum: Any
LocationStatusEnum: Any
ModuleAirflowEnum: Any
ModuleStatusEnum: Any
PortTypeEnum: Any
PowerFeedPhaseEnum: Any
PowerFeedStatusEnum: Any
PowerFeedSupplyEnum: Any
PowerFeedTypeEnum: Any
PowerOutletFeedLegEnum: Any
PowerOutletStatusEnum: Any
PowerOutletTypeEnum: Any
PowerPortTypeEnum: Any
RackAirflowEnum: Any
RackDimensionUnitEnum: Any
RackFormFactorEnum: Any
RackReservationStatusEnum: Any
RackStatusEnum: Any
RackWidthEnum: Any
SiteStatusEnum: Any
SubdeviceRoleEnum: Any
VirtualDeviceContextStatusEnum: Any
