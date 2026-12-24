# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Any

import django_tables2 as tables
from netbox.tables import NetBoxTable, columns

from .spec import PLUGIN_FKS, SPECS, ModelSpec

# An empty list shows the table's dash, like a missing value.
NO_ITEMS = (None, "", list[str]())

#: model -> table class.
TABLES: dict[type, type[NetBoxTable]] = {}


def _column(name: str, field: Any) -> object | None:
    """The column one spec field needs; None keeps the table's default."""
    if name in PLUGIN_FKS and not field.many_to_many:
        return tables.Column(linkify=True)
    kind: str = field.get_internal_type()
    if kind == "BooleanField":
        return columns.BooleanColumn()
    if kind == "ArrayField":
        return columns.ArrayColumn(empty_values=NO_ITEMS)
    return columns.ChoiceFieldColumn() if field.choices else None


def _build(spec: ModelSpec) -> type[NetBoxTable]:
    name = spec.model._meta.model_name
    attrs: dict[str, object] = {
        spec.fields[0]: tables.Column(linkify=True),
        "tags": columns.TagColumn(url_name=f"plugins:netbox_host:{name}_list"),
    }
    host = ("device", "virtual_machine") if spec.host_scoped else ()
    # A first field that links a parent can't open the row, so the ID column leads (screen walk W9).
    row_link = ("id",) if spec.model._meta.get_field(spec.fields[0]).is_relation else ()
    if spec.host_scoped:
        attrs["device"] = tables.Column(linkify=True)
        attrs["virtual_machine"] = tables.Column(linkify=True)
    for field in spec.fields[1:]:
        column = _column(field, spec.model._meta.get_field(field))
        if column is not None:
            attrs[field] = column
    attrs["Meta"] = type(
        "Meta",
        (NetBoxTable.Meta,),
        {
            "model": spec.model,
            "fields": ("pk", "id", *host, *spec.fields, "tags", "created", "last_updated"),
            "default_columns": (*row_link, *host, *spec.fields[:5]),
        },
    )
    return type(f"{spec.model.__name__}Table", (NetBoxTable,), attrs)


for _spec in SPECS:
    TABLES[_spec.model] = _build(_spec)
