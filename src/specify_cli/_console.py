from __future__ import annotations

from typing import NoReturn

import typer
from rich.align import Align
from rich.console import Console
from rich.text import Text
from typer.core import TyperGroup

BANNER = """
███████╗██████╗ ███████╗ ██████╗██████╗ ███╗   ███╗
██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗████╗ ████║
███████╗██████╔╝█████╗  ██║     ██████╔╝██╔████╔██║
╚════██║██╔═══╝ ██╔══╝  ██║     ██╔═══╝ ██║╚██╔╝██║
███████║██║     ███████╗╚██████╗██║     ██║ ╚═╝ ██║
╚══════╝╚═╝     ╚══════╝ ╚═════╝╚═╝     ╚═╝     ╚═╝
"""

TAGLINE = "spec-kit-pm - Spec-Driven Project Management Toolkit"

console = Console(highlight=False)

err_console = Console(stderr=True, highlight=False)


def show_banner() -> None:
    colors = ["bright_blue", "blue", "cyan", "bright_cyan", "white", "bright_white"]
    banner = Text()
    for line, color in zip(BANNER.strip("\n").split("\n"), colors, strict=True):
        banner.append(line + "\n", style=color)
    console.print(Align.center(banner))
    console.print(Align.center(Text(TAGLINE, style="italic bright_yellow")))
    console.print()


def fail(message: str) -> NoReturn:
    """Print an error and end with exit code 1"""
    err_console.print("[red]Error:[/red]", Text(message))
    raise typer.Exit(1)


class BannerGroup(TyperGroup):
    """Show the banner above the help of the main command"""

    def format_help(self, ctx, formatter) -> None:
        show_banner()
        super().format_help(ctx, formatter)
