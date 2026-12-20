# SPDX-License-Identifier: AGPL-3.0-or-later
# HostFile.indent: leading whitespace for key entries inside a section.

from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ('netbox_host', '0001_initial'),
    ]

    operations: list[Operation] = [
        migrations.AddField(
            model_name='hostfile',
            name='indent',
            field=models.CharField(blank=True, max_length=16),
        ),
    ]
