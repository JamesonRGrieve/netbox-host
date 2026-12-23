# SPDX-License-Identifier: AGPL-3.0-or-later
from importlib import import_module

from django.urls import URLPattern, URLResolver, include, path
from utilities.urls import get_model_urls

from .bulk import bulk_for_lists
from .spec import SPECS

import_module("netbox_host.views")  # registers the model views

urlpatterns: list[URLPattern | URLResolver] = []
for _spec in SPECS:
    name: str | None = _spec.model._meta.model_name
    urlpatterns += [
        path(f"{_spec.slug}/", include(get_model_urls("netbox_host", name, detail=False))),
        path(f"{_spec.slug}/<int:pk>/", include(get_model_urls("netbox_host", name))),
    ]
urlpatterns += bulk_for_lists(urlpatterns)
