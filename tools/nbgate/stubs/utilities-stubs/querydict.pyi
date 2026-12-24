from typing import Any

from django.http import QueryDict

def dict_to_querydict(d: dict[str, Any], mutable: bool = True) -> QueryDict: ...
