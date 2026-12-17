"""specpm check: what is available on this computer and in the current directory"""

from __future__ import annotations

import shutil
from pathlib import Path

from rich.table import Table

from ._agent_config import AGENTS, KIT_DIR, load_commands
from ._assets import kit_root
from ._console import console, fail, show_banner


def check() -> None:
    """Check tools, agents, and the kit in the current directory"""
    show_banner()
    source = kit_root()
    table = Table(show_header=False, box=None, padding=(0, 2, 0, 0))

    def row(found: bool, name: str, note: str) -> None:
        table.add_row("[green]●[/green]" if found else "[yellow]○[/yellow]", name, f"[dim]{note}[/dim]")

    for tool, use in (("git", "version control"), ("uv", "runs the reference scripts")):
        found = shutil.which(tool) is not None
        row(found, tool, use if found else f"not found, {use}")
    for agent in AGENTS.values():
        row(agent.installed(), agent.title, "available" if agent.installed() else "not found")
    local = Path.cwd() / KIT_DIR
    row(local.is_dir(), KIT_DIR, "kit in this directory" if local.is_dir() else "not here, run specpm init .")
    for agent in AGENTS.values() if local.is_dir() else ():
        names = [c.name for c in load_commands(local) if (Path.cwd() / agent.path.format(c.name)).is_file()]
        if names:
            row(True, f"{agent.title} commands", ", ".join(agent.invocation.format(n) for n in names))
    console.print(table)
    if not source:
        fail("Files of the kit are missing, reinstall specpm")
