"""specpm version"""

from __future__ import annotations

import platform

from ._assets import kit_root, kit_version
from ._console import console


def version() -> None:
    """Show the version of the kit and where its files come from"""
    console.print(f"specpm {kit_version()}\nPython {platform.python_version()}, {platform.system()}")
    console.print(f"Kit files: {kit_root() or 'missing'}", markup=False, soft_wrap=True)
