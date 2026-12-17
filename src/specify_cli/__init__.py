"""specpm: command line tool of spec-kit-pm.

Run from a checkout of the kit:

    uv run specpm init <project>
    uv run specpm check
"""

from __future__ import annotations

import sys

import typer
from rich.align import Align

from ._assets import kit_version
from ._console import BannerGroup, console, show_banner
from .command_check import check
from .command_init import init
from .command_version import version

app = typer.Typer(
    name="specpm",
    help="Set up spec-driven project management with spec-kit-pm",
    add_completion=False,
    invoke_without_command=True,
    cls=BannerGroup,
)
app.command()(init)
app.command()(check)
app.command()(version)


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"specpm {kit_version()}")
        raise typer.Exit()


@app.callback()
def callback(
    ctx: typer.Context,
    show_version: bool = typer.Option(
        False, "--version", "-V", callback=_version_callback, is_eager=True, help="Show version and exit"
    ),
) -> None:
    """Show the banner when no command is given"""
    if ctx.invoked_subcommand is None:
        show_banner()
        console.print(Align.center("[dim]Run 'specpm --help' for usage information[/dim]"))
        console.print()


def main() -> None:
    # the banner does not fit legacy Windows code pages when the output is redirected
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    app()
