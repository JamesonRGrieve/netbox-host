from collections.abc import Iterator, Sequence
from enum import Enum
from typing import Any, ClassVar

__all__ = ("ChoiceSet", "unpack_grouped_choices")

class ChoiceSetMeta(type):
    def __call__(cls) -> list[tuple[Any, Any]]: ...
    def __iter__(cls) -> Iterator[tuple[Any, Any]]: ...

class ChoiceSet(metaclass=ChoiceSetMeta):
    key: ClassVar[str]
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]]
    # Both are filled in by ChoiceSetMeta.
    _choices: ClassVar[list[tuple[Any, Any]]]
    colors: ClassVar[dict[str, str]]
    @classmethod
    def values(cls) -> list[Any]: ...
    @classmethod
    def as_enum(cls, name: str | None = None, prefix: str = "") -> type[Enum]: ...

def unpack_grouped_choices(choices: Sequence[tuple[Any, Any]]) -> list[tuple[Any, Any]]: ...
