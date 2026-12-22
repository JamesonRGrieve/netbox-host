# Type stubs for the NetBox plugin gate

NetBox ships no type information, so a strict type check of a plugin sees every NetBox attribute as unknown. These
stubs describe the parts our plugins use. Only the type checker reads them; nothing here runs or is installed.

- **NetBox 4.6.1** (`netbox`, `core`, `dcim`, `extras`, `ipam`, `tenancy`, `users`, `utilities`, `virtualization`,
  `vpn`, `wireless`): generated from NetBox's source, then corrected. NetBox is Apache-2.0. Where the source has no
  annotation, parameters are `Any` and the return type is inferred.
  Since NetBox 4.7 support (2026-12-22) they also hold the few 4.7 names a plugin imports in place of a 4.6 name
  that 4.7 removed (`utilities.testing.ChangeLoggedFilterSetTestMixin`), each an alias of its 4.6 class.
- **Libraries without usable types** (`django_filters`, `django_tables2`, `drf_spectacular`, `mptt`, `pytest`,
  `strawberry_django`, `taggit`): written by hand for what NetBox and the plugins use.
- **`django`, `rest_framework`** and the small packages they pull in: django-stubs and djangorestframework-stubs (MIT),
  with local corrections.
- **Placeholders** (`netbox_dns`, `netbox_inventory`, `netbox_load_balancing`): only the names our plugins import, and
  every attribute is `Any`. They check nothing about those plugins.

Update them when the gate's NetBox version changes or a plugin uses something new. A plugin declares its own foreign
keys' `<name>_id` attributes and reverse relations; stubs can't know those. After a change, run the ratchet on every
plugin: one stub can move all their numbers.
