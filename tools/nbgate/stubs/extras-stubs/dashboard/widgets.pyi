from typing import Any, ClassVar

from django import forms

class WidgetConfigForm(forms.Form): ...

class DashboardWidget:
    description: ClassVar[Any]
    default_title: ClassVar[Any]
    default_config: ClassVar[dict[str, Any]]
    width: int
    height: int
    id: str
    title: Any
    color: str | None
    config: dict[str, Any]
    x: int | None
    y: int | None

    class ConfigForm(WidgetConfigForm): ...

    def __init__(
        self,
        id: str | None = None,
        title: str | None = None,
        color: str | None = None,
        config: dict[str, Any] | None = None,
        width: int | None = None,
        height: int | None = None,
        x: int | None = None,
        y: int | None = None,
    ) -> None: ...
    def set_layout(self, grid_item: dict[str, Any]) -> None: ...
    def render(self, request: Any) -> str: ...
    @property
    def name(self) -> str: ...
    @property
    def form_data(self) -> dict[str, Any]: ...
