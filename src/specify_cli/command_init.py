"""specpm init: install the kit and the adapters of one agent into a repository"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from typing import Annotated

import typer
from rich.markup import escape
from rich.prompt import Prompt

from ._agent_config import AGENTS, KIT_DIR, load_commands
from ._assets import KIT_ITEMS, kit_root
from ._console import console, fail, show_banner

IGNORED = shutil.ignore_patterns("__pycache__", "*.pyc", ".venv", ".pytest_cache")


def choose_agent(requested: str | None) -> str:
    if requested:
        if requested.lower() not in AGENTS:
            fail(f"Unknown agent '{requested}'. Supported: {', '.join(AGENTS)}")
        return requested.lower()
    found = [key for key, agent in AGENTS.items() if agent.installed()]
    if len(found) == 1:
        return found[0]
    if not sys.stdin.isatty():
        fail(f"Choose an agent with --integration ({', '.join(AGENTS)})")
    return Prompt.ask("AI agent", choices=list(AGENTS), default=(found or list(AGENTS))[0], console=console)


def install_kit(source: Path, target: Path, force: bool) -> str:
    """Copy the kit; returns what was done"""
    if (target / ".git").exists():
        return "kept, it is a git checkout or submodule"
    if source.resolve() == target.resolve():
        return "kept, the command runs from it"
    if target.exists() and not force:
        return "kept, use --force to refresh it"
    refreshed = target.exists()
    for item in KIT_ITEMS:
        if (source / item).is_dir():
            shutil.copytree(source / item, target / item, dirs_exist_ok=True, ignore=IGNORED)
        else:
            target.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / item, target / item)
    return "refreshed" if refreshed else "installed"


def init(
    project: Annotated[str | None, typer.Argument(help="Directory to create, or '.' for the current one")] = None,
    here: Annotated[bool, typer.Option("--here", help="Use the current directory")] = False,
    agent: Annotated[str | None, typer.Option("--integration", "--agent", "--ai", help=f"AI agent: {', '.join(AGENTS)}")] = None,
    force: Annotated[
        bool, typer.Option("--force", help="Overwrite kit files and adapters, allow a directory that is not empty")
    ] = False,
) -> None:
    """Install the kit and the /specpm commands of an AI agent into a repository"""
    if here and project not in (None, "."):
        fail("Use either a project directory or --here, not both")
    if not here and not project:
        fail("Name a project directory, or use '.' or --here for the current one")
    in_place = here or project == "."
    root = Path.cwd() if in_place else Path(project).expanduser().resolve()
    if root.exists() and not root.is_dir():
        fail(f"{root} is not a directory")
    if not in_place and not force and root.is_dir() and any(root.iterdir()):
        fail(f"{root} is not empty. Run 'specpm init .' inside it, or use --force")
    source = kit_root()
    if not source:
        fail("Files of the kit are missing, reinstall specpm")
    key = choose_agent(agent)

    show_banner()
    chosen = AGENTS[key]
    console.print(f"[cyan]Project:[/cyan] {escape(str(root))}\n[cyan]Agent:[/cyan]   {chosen.title}\n", soft_wrap=True)
    try:
        console.print(f"[green]●[/green] {KIT_DIR}/ [dim]({install_kit(source, root / KIT_DIR, force)})[/dim]")
        # the adapters must match the kit that is really there, e.g. a pinned submodule
        commands = load_commands(root / KIT_DIR)
        for command in commands:
            path = root / chosen.path.format(command.name)
            if path.exists() and not force:
                state, symbol = "kept, use --force to overwrite it", "[yellow]○[/yellow]"
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(chosen.render(command), encoding="utf-8", newline="\n")
                state, symbol = "written", "[green]●[/green]"
            console.print(f"{symbol} {escape(path.relative_to(root).as_posix())} [dim]({state})[/dim]", soft_wrap=True)
    except OSError as error:
        fail(str(error))
    if not commands:
        fail(f"No command specifications in {root / KIT_DIR / 'commands'}")

    console.print("\n[bold]Next steps[/bold]")
    steps = [] if in_place else [f"cd {escape(str(root))}"]
    steps.append(f"Start {chosen.title} and run [cyan]{chosen.invocation.format('init')}[/cyan] to draft the Charter")
    for number, step in enumerate(steps, 1):
        console.print(f"  {number}. {step}", soft_wrap=True)
