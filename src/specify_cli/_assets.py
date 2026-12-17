"""Files of the kit: bundled in an installed package, or read from a checkout"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as package_version
from pathlib import Path

# What an adopting repository gets; pyproject.toml bundles the same items
KIT_ITEMS = (
    "agents", "body-of-knowledge", "commands", "contracts", "principles", "profiles", "project-profiles",
    "scripts", "templates", "workflows",
    "CLAUDE.md", "LICENSE", "README.cs.md", "README.md",
)


def kit_root() -> Path | None:
    """Directory holding KIT_ITEMS, None when the installation is incomplete"""
    package = Path(__file__).resolve().parent
    for root in (package / "core_pack", package.parents[1]):
        if all((root / item).exists() for item in KIT_ITEMS):
            return root
    return None


def kit_version() -> str:
    try:
        return package_version("specpm-cli")
    except PackageNotFoundError:
        return "unknown"
