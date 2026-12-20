# SPDX-License-Identifier: AGPL-3.0-or-later
# HostPackage.group: the install step a package belongs to on its host (empty: the default step).

from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ('netbox_host', '0002_hostfile_indent'),
    ]

    operations: list[Operation] = [
        migrations.AddField(
            model_name='hostpackage',
            name='group',
            field=models.CharField(blank=True, max_length=64),
        ),
    ]
