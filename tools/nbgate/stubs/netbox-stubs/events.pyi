from dataclasses import dataclass
from typing import Any

__all__ = (
    "EVENT_TYPE_KIND_DANGER",
    "EVENT_TYPE_KIND_INFO",
    "EVENT_TYPE_KIND_SUCCESS",
    "EVENT_TYPE_KIND_WARNING",
    "EventType",
    "get_event_text",
    "get_event_type",
    "get_event_type_choices",
)

EVENT_TYPE_KIND_INFO: str
EVENT_TYPE_KIND_SUCCESS: str
EVENT_TYPE_KIND_WARNING: str
EVENT_TYPE_KIND_DANGER: str

def get_event_type(name: str) -> EventType | None: ...
def get_event_text(name: str) -> Any: ...
def get_event_type_choices() -> list[tuple[str, Any]]: ...
@dataclass
class EventType:
    name: str
    text: Any
    kind: str = ...
    destructive: bool = ...
    def register(self) -> None: ...
    @property
    def color(self) -> str | None: ...
    @property
    def icon(self) -> str | None: ...
