from typing import Any, overload

from django.contrib.auth.models import AnonymousUser
from django.db.models import Manager, Model, Prefetch, QuerySet
from django.db.models.manager import ManyToManyRelatedManager, RelatedManager
from django.db.models.query import _Model, _Row
from typing_extensions import Self, TypeVar

_M = TypeVar("_M", bound=Model)

__all__ = ("RestrictedPrefetch", "RestrictedQuerySet")

class RestrictedPrefetch(Prefetch[Any]):
    restrict_user: Any
    restrict_action: str
    def __init__(self, lookup: str, user: Any, action: str = "view", queryset: QuerySet[Any] | None = None, to_attr: str | None = None) -> None: ...
    def get_current_querysets(self, level: int) -> Any: ...

class RestrictedQuerySet(QuerySet[_Model, _Row]):
    def restrict(self, user: Any, action: str = "view") -> Self: ...

class RestrictedManager(Manager[_M, RestrictedQuerySet[_M]]):
    def restrict(self, user: Any, action: str = "view") -> RestrictedQuerySet[_M]: ...

class _RestrictedManagerAccessor:
    # `objects = RestrictedQuerySet.as_manager()` on netbox.models.BaseModel: a manager typed by the model it is read from.
    @overload
    def __get__(self, instance: None, owner: type[_M]) -> RestrictedManager[_M]: ...
    @overload
    def __get__(self, instance: _M, owner: type[_M]) -> RestrictedManager[_M]: ...

class RestrictedRelatedManager(RelatedManager[_M, RestrictedQuerySet[_M]]):
    def restrict(self, user: Any, action: str = "view") -> RestrictedQuerySet[_M]: ...

class RestrictedManyToManyManager(ManyToManyRelatedManager[_M, Model, RestrictedQuerySet[_M]]):
    def restrict(self, user: Any, action: str = "view") -> RestrictedQuerySet[_M]: ...

class TreeQuerySet(RestrictedQuerySet[_Model, _Row]):
    # mptt.querysets.TreeQuerySet mixed with RestrictedQuerySet (utilities.mptt).
    def get_descendants(self, include_self: bool = False) -> Self: ...
    def get_ancestors(self, ascending: bool = False, include_self: bool = False) -> Self: ...
    def get_cached_trees(self) -> list[Any]: ...

class TreeManager(Manager[_M, TreeQuerySet[_M, _M]]):
    def restrict(self, user: Any, action: str = "view") -> TreeQuerySet[_M, _M]: ...
    def get_descendants(self, include_self: bool = False) -> TreeQuerySet[_M, _M]: ...
    def get_ancestors(self, ascending: bool = False, include_self: bool = False) -> TreeQuerySet[_M, _M]: ...

class _TreeManagerAccessor:
    # `objects = TreeManager()` on netbox.models.NestedGroupModel.
    @overload
    def __get__(self, instance: None, owner: type[_M]) -> TreeManager[_M]: ...
    @overload
    def __get__(self, instance: _M, owner: type[_M]) -> TreeManager[_M]: ...
