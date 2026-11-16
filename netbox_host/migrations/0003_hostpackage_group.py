# SPDX-License-Identifier: AGPL-3.0-or-later
# HostPackage.group: the install step a package belongs to on its host (empty: the default step).

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_host', '0002_hostfile_indent'),
    ]

    operations = [
        migrations.AddField(
            model_name='hostpackage',
            name='group',
            field=models.CharField(blank=True, max_length=64),
        ),
    ]
