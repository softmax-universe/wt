from typing import Optional

import typer

from softmaxwt.app import app
from softmaxwt.command import resolve_open_worktree
from softmaxwt.config import InplaceOpenerConfig
from softmaxwt.isolation.common import IsolationMode
from softmaxwt.opener import inplace
from softmaxwt.shells import ShellType
from softmaxwt.worktree import complete_worktree_name


@app.command()
def attach(
    name: Optional[str] = typer.Argument(
        None,
        help="Name of the worktree to attach to (inferred from cwd if omitted)",
        autocompletion=complete_worktree_name,
    ),
    mode: IsolationMode = typer.Option(IsolationMode.raw, "--mode", "-m", help="Isolation mode."),
    shell: ShellType = typer.Option(ShellType.shell, "--shell", "-s", help="Shell mode."),
):
    """Attach to a worktree in the current terminal (always in-place, one shell)."""
    root, worktree_path, name = resolve_open_worktree(name)
    config = InplaceOpenerConfig(shell=shell, mode=mode)
    inplace.open(root, worktree_path, name, config)
