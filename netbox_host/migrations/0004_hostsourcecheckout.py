# SPDX-License-Identifier: AGPL-3.0-or-later
# HostSourceCheckout: code a host fetches from a public git repository at a ref (typed home of the device custom
# field opnsense_source_plugins, N1, card 593). Schema only; values are copied by an API script.

from __future__ import annotations

from typing import TYPE_CHECKING

import django.core.validators
import django.db.models.deletion
import netbox.models.deletion
import taggit.managers
import utilities.json
from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ('dcim', '0234_cablepath_nodes_index'),
        ('extras', '0138_customfieldchoiceset_choice_colors'),
        ('virtualization', '0056_virtualmachine_render_config_permission'),
        ('netbox_host', '0003_hostpackage_group'),
    ]

    operations: list[Operation] = [
        migrations.CreateModel(
            name='HostSourceCheckout',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('created', models.DateTimeField(auto_now_add=True, null=True)),
                ('last_updated', models.DateTimeField(auto_now=True, null=True)),
                ('custom_field_data', models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ('name', models.CharField(max_length=64)),
                ('repository', models.CharField(max_length=255, validators=[django.core.validators.RegexValidator('^(https://\\S+|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)$', 'owner/name on GitHub, or an https:// clone URL.')])),
                ('ref', models.CharField(default='main', max_length=128)),
                ('subdirectory', models.CharField(blank=True, max_length=255, validators=[django.core.validators.RegexValidator('^(?!/)(?!.*\\.\\.)\\S+$', 'A relative path inside the repository.')])),
                ('device', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='dcim.device')),
                ('tags', taggit.managers.TaggableManager(through='extras.TaggedItem', to='extras.Tag')),
                ('virtual_machine', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='virtualization.virtualmachine')),
            ],
            options={
                'verbose_name': 'Host Source Checkout',
                'ordering': ('device', 'virtual_machine', 'name'),
            },
            bases=(netbox.models.deletion.DeleteMixin, models.Model),
        ),
        migrations.AddConstraint(
            model_name='hostsourcecheckout',
            constraint=models.CheckConstraint(condition=models.Q(models.Q(('device__isnull', False), ('virtual_machine__isnull', True)), models.Q(('device__isnull', True), ('virtual_machine__isnull', False)), _connector='OR'), name='netbox_host_hostsourcecheckout_one_host'),
        ),
        migrations.AddConstraint(
            model_name='hostsourcecheckout',
            constraint=models.UniqueConstraint(condition=models.Q(('device__isnull', False)), fields=('device', 'name'), name='netbox_host_hostsourcecheckout_unique_device'),
        ),
        migrations.AddConstraint(
            model_name='hostsourcecheckout',
            constraint=models.UniqueConstraint(condition=models.Q(('virtual_machine__isnull', False)), fields=('virtual_machine', 'name'), name='netbox_host_hostsourcecheckout_unique_vm'),
        ),
    ]
