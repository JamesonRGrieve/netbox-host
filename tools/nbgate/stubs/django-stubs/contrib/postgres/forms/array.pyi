from collections.abc import Callable
from typing import Any

from django import forms
from django.forms.widgets import Widget

class SimpleArrayField(forms.CharField):
    base_field: forms.Field
    delimiter: str
    min_length: int | None
    max_length: int | None
    def __init__(
        self,
        base_field: forms.Field,
        *,
        delimiter: str = ",",
        max_length: int | None = None,
        min_length: int | None = None,
        **kwargs: Any,
    ) -> None: ...
    def clean(self, value: Any) -> list[Any]: ...
    def prepare_value(self, value: Any) -> Any: ...
    def to_python(self, value: Any) -> list[Any]: ...
    def validate(self, value: Any) -> None: ...
    def run_validators(self, value: Any) -> None: ...
    def has_changed(self, initial: Any, data: Any) -> bool: ...

class SplitArrayWidget(Widget):
    widget: Any
    size: int
    def __init__(self, widget: Any, size: int, **kwargs: Any) -> None: ...

class SplitArrayField(forms.Field):
    base_field: forms.Field
    size: int
    remove_trailing_nulls: bool
    def __init__(self, base_field: forms.Field, size: int, *, remove_trailing_nulls: bool = False, **kwargs: Any) -> None: ...
