# SPDX-License-Identifier: AGPL-3.0-or-later
# N4 (card 593): host owns accounts. HostGroup.privileges/description and HostUser.enabled/api_key/description take
# over netbox-system-services' DeviceAccessGroup and DeviceLocalAccount. Schema only; rows are copied by an API script.

import django.contrib.postgres.fields
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_host', '0004_hostsourcecheckout'),
    ]

    operations = [
        migrations.AddField(
            model_name='hostgroup',
            name='privileges',
            field=django.contrib.postgres.fields.ArrayField(base_field=models.CharField(max_length=128), blank=True, default=list, size=None),
        ),
        migrations.AddField(
            model_name='hostgroup',
            name='description',
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name='hostuser',
            name='enabled',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='hostuser',
            name='api_key',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='hostuser',
            name='description',
            field=models.CharField(blank=True, max_length=200),
        ),
    ]
