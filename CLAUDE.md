# netbox-host — Agent Operating Guide

Cross-repo standards live in the Zephyrex SOP collective (read over the `nextcloud` MCP):
*Stack Standards → Python*, *Control Plane & Pipeline → NetBox Modelling* and
*NetBox Plugins (install & enable)*. This file adds repo specifics.

## What this is

The NetBox 4.6 and 4.7 plugin for host and container OS configuration: groups, users, directories,
symlinks, managed files (with ordered entries), systemd units, packages and source checkouts (code fetched from a
public git repository at a ref, e.g. an in-house OPNsense plugin; typed home of the device custom field
`opnsense_source_plugins`, whose listen endpoint is a native `ipam.Service` on the same host). Every row is scoped
to exactly one `dcim.Device` or `virtualization.VirtualMachine`, enforced by a check constraint
and `clean()`. Per-host uniqueness is a pair of conditional unique constraints.

## Layout

- `models.py` holds the models. Their base, `HostScopedModel`, and `host_constraints()` are netbox-services'
  (`netbox_services.hostscope`, N3), so netbox-services is a required plugin; constraint names keep the
  `netbox_host_` prefix.
- `spec.py` declares each model's fields once. The serializers, filtersets, forms, tables, views
  and URLs are all generated from it, so a new field goes into the model and `spec.py` only.
- `migrations/` are generated with `makemigrations` against NetBox 4.6.1 and reviewed by hand.

## Accounts (N4, card 593)

Host owns accounts, OS and appliance alike. `HostGroup.privileges` holds an appliance's privilege ids for the group's
members (OPNsense System → Access → Groups); `HostUser.enabled`, `api_key` and `description` cover an appliance's local
account, whose group is its `primary_group`. They take over netbox-system-services' DeviceAccessGroup and
DeviceLocalAccount. An API key's OpenBao path is a netbox-services SecretReference on the HostUser (N8), never a field
here; no login password is ever set.

## Rules

- No secret is ever a value. A file entry that needs one sets `openbao_path` and leaves `value`
  empty; `clean()` rejects both together.
- `separator` and `value` keep leading and trailing whitespace (`WHITESPACE_FIELDS`); never let a
  form or serializer strip them.
- Tests use the real database and API client, no mocks.

## Gate and ratchets

Never run lint, type checks or tests on the desktop. The gate runs on a build runner under a Chief of
Staff GO, on an ephemeral NetBox at prod's release (SOP *NetBox Plugins → Running a suite on an
ephemeral NetBox*), in two tiers. The slow tier runs only once the fast tier is green at that SHA.

- **Fast:** `tools/test_ratchet.py`, then `ruff format --check` (zero diff, hard), then the measured
  metrics: `ruff check`, `basedpyright --strict` (app and tests counted apart), `--verifytypes`
  (needs `netbox_host/py.typed`), `vulture --min-confidence 80`, and `tools/ratchet.py scan`
  (suppressions, unlinked TODOs, `TODO(dry)`, models no test names, CSS). Then
  `tools/ratchet.py check fast`.
- **Migration check:** `makemigrations --check --dry-run` for every plugin, before migrate and any suite; drift ends
  the run.
- **Slow:** the suite under coverage
  (`[tool.coverage]` in `pyproject.toml`, branch, migrations and tests omitted), then
  `tools/ratchet.py check slow` and `final`.

`.ratchet-baseline.json` holds every metric. A metric may improve and never regress. The gate never
writes the baseline: a seed or an improvement fails the run with the whole baseline printed between
`RATCHET_BASELINE_BEGIN` and `RATCHET_BASELINE_END`, and that block is committed as the new baseline.
`tools/ratchet.py` and `tools/test_ratchet.py` are the **reference copies** for every netbox-*
plugin; the others carry them byte-identical (checked by md5), and a change lands here first.

`tools/nbgate/` is the gate itself for every netbox-* plugin (moved out of a session scratchpad, 2026-12-16):
`job.sh` (the outer launcher, run detached on a granted lane), `inner.sh` (the run inside the memory cap) and a
manifest per run (`buildout.manifest` is nbgate35's set: every SI 186 plugin in prod order). A change to the gate lands
here, and a run's md5s go to Chief of Staff with its REQUEST.
