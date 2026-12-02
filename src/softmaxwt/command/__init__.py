from pathlib import Path

import typer

from softmaxwt.worktree import current_worktree_name, git_root


def resolve_open_worktree(name: str | None) -> tuple[Path, Path, str]:
    """Resolve a named or current worktree for terminal openers."""
    if name is None:
        name = current_worktree_name()
        if name is None:
            typer.echo("Not inside a worktree — please specify a name.")
            raise typer.Exit(1)

    root = git_root()
    worktree_path = root / ".worktrees" / name
    if not worktree_path.exists():
        typer.echo(f"Worktree not found: {worktree_path}")
        raise typer.Exit(1)

    return root, worktree_path, name
