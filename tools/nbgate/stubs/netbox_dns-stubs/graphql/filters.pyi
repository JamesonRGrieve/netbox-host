# Untyped placeholder: netbox_dns is not installed on the lint path, so these names are declared as Any.
# Only names imported by the netbox-* repos are listed; no fields or signatures are described.
from typing import Any

class _UntypedMeta(type):
    def __getattr__(cls, name: str) -> Any: ...


class NetBoxDNSZoneFilter(metaclass=_UntypedMeta):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
