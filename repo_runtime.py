from __future__ import annotations

import sys
from pathlib import Path


def repo_root_from(file_path: str | Path) -> Path:
    path = Path(file_path).resolve()
    return path.parent if path.is_file() else path


def ensure_repo_root_on_syspath(file_path: str | Path) -> Path:
    root = repo_root_from(file_path)
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    return root

def confined_path(root: Path, path: Path) -> Path:
    """Check a path relative to a trusted root; reject traversal and symlink components.

    This is a local snapshot guard, not a race-proof sandbox for a hostile filesystem.
    """
    if '..' in path.parts or '..' in root.parts:
        raise ValueError('path traversal')
    root = root.absolute()
    target = path if path.is_absolute() else root / path
    try:
        rel = target.relative_to(root)
    except ValueError as exc:
        raise ValueError('path escapes root') from exc
    current = root
    if current.is_symlink():
        raise ValueError('symlink root')
    for component in rel.parts:
        current = current / component
        if current.is_symlink():
            raise ValueError('symlink component')
    resolved = target.resolve()
    resolved.relative_to(root.resolve())
    return resolved
