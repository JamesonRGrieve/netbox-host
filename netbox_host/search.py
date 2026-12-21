# SPDX-License-Identifier: AGPL-3.0-or-later
"""Global search: NetBox's search box finds these records by name first, then by their other text."""

from __future__ import annotations

from netbox.search import SearchIndex

from .models import (
    HostDirectory,
    HostFile,
    HostFileEntry,
    HostGroup,
    HostPackage,
    HostSourceCheckout,
    HostSymlink,
    HostSystemdUnit,
    HostUser,
)


class HostDirectoryIndex(SearchIndex):
    model = HostDirectory
    fields: tuple[tuple[str, int], ...] = (("path", 100),)
    display_attrs: tuple[str, ...] = ()


class HostFileIndex(SearchIndex):
    model = HostFile
    fields: tuple[tuple[str, int], ...] = (("path", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class HostFileEntryIndex(SearchIndex):
    model = HostFileEntry
    fields: tuple[tuple[str, int], ...] = (("key", 100), ("section", 300))
    display_attrs: tuple[str, ...] = ()


class HostGroupIndex(SearchIndex):
    model = HostGroup
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class HostPackageIndex(SearchIndex):
    model = HostPackage
    fields: tuple[tuple[str, int], ...] = (("name", 100),)
    display_attrs: tuple[str, ...] = ()


class HostSourceCheckoutIndex(SearchIndex):
    model = HostSourceCheckout
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("repository", 300))
    display_attrs: tuple[str, ...] = ()


class HostSymlinkIndex(SearchIndex):
    model = HostSymlink
    fields: tuple[tuple[str, int], ...] = (("path", 100), ("target", 150))
    display_attrs: tuple[str, ...] = ()


class HostSystemdUnitIndex(SearchIndex):
    model = HostSystemdUnit
    fields: tuple[tuple[str, int], ...] = (("name", 100),)
    display_attrs: tuple[str, ...] = ()


class HostUserIndex(SearchIndex):
    model = HostUser
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


indexes: tuple[type[SearchIndex], ...] = (
    HostDirectoryIndex,
    HostFileIndex,
    HostFileEntryIndex,
    HostGroupIndex,
    HostPackageIndex,
    HostSourceCheckoutIndex,
    HostSymlinkIndex,
    HostSystemdUnitIndex,
    HostUserIndex,
)
