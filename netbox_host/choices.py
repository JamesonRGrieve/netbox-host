# SPDX-License-Identifier: AGPL-3.0-or-later
from collections.abc import Sequence
from typing import Any, ClassVar

from utilities.choices import ChoiceSet


class FileFormatChoices(ChoiceSet):
    """How a managed file's entries render. The provider owns the exact syntax per format."""

    INI = "ini"
    ENV = "env"
    KEY_VALUE = "key_value"
    SYSTEMD = "systemd"
    LINES = "lines"

    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (INI, "INI ([section] key = value)"),
        (ENV, "Environment (KEY=value)"),
        (KEY_VALUE, "Key/value (key value, with the file's separator)"),
        (SYSTEMD, "systemd unit ([Section] Key=value, repeatable keys)"),
        (LINES, "Lines (value only, one per entry)"),
    )


class PackageManagerChoices(ChoiceSet):
    APT = "apt"
    UV = "uv"
    PNPM = "pnpm"
    NPM = "npm"
    PKG = "pkg"

    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (APT, "apt"),
        (UV, "uv"),
        (PNPM, "pnpm"),
        (NPM, "npm"),
        (PKG, "pkg (FreeBSD)"),
    )


class PackageStateChoices(ChoiceSet):
    PRESENT = "present"
    ABSENT = "absent"

    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (PRESENT, "Present", "green"),
        (ABSENT, "Absent", "red"),
    )
