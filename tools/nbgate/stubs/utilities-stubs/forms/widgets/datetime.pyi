from typing import Any
from django import forms

__all__ = ("DatePicker", "DateTimePicker", "TimePicker")

class DatePicker(forms.TextInput):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class DateTimePicker(forms.TextInput):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class TimePicker(forms.TextInput):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
