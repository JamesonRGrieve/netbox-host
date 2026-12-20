# Untyped placeholder: netbox_inventory is not installed on the lint path. These are Django models whose attributes are Any.
# Only names imported by the netbox-* repos are listed; no fields or signatures are described.
from typing import Any

from django.db.models import Model

class Asset(Model):
    def __getattr__(self, name: str) -> Any: ...
    def __setattr__(self, name: str, value: Any) -> None: ...

class InventoryItemType(Model):
    def __getattr__(self, name: str) -> Any: ...
    def __setattr__(self, name: str, value: Any) -> None: ...

