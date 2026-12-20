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
from typing import Annotated
import strawberry
_T = TypeVar('_T')

__all__ = ('CabledObjectMixin', 'PathEndpointMixin')
class CabledObjectMixin:
    cable: Annotated['CableType', strawberry.lazy('dcim.graphql.types')] | None
    link_peers: list[Annotated[Annotated['CircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('LinkPeerType')]]
class PathEndpointMixin:
    connected_endpoints: list[Annotated[Annotated['CircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['VirtualCircuitTerminationType', strawberry.lazy('circuits.graphql.types')] | Annotated['ConsolePortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ConsoleServerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['FrontPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['InterfaceType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerFeedType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerOutletType', strawberry.lazy('dcim.graphql.types')] | Annotated['PowerPortType', strawberry.lazy('dcim.graphql.types')] | Annotated['ProviderNetworkType', strawberry.lazy('circuits.graphql.types')] | Annotated['RearPortType', strawberry.lazy('dcim.graphql.types')], strawberry.union('ConnectedEndpointType')]]
