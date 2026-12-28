from __future__ import annotations

from pathlib import Path

MAX_RUNBOOK_BYTES = 200_000  # 200 KB cap so one huge file cannot blow up token costs.


class RunbookLoadError(Exception):
    """Base error for all runbook loading failures."""


class InvalidRunbookPathError(RunbookLoadError):
    """Raised when a filename tries to escape the runbooks folder or is not .md."""


class RunbookNotFoundError(RunbookLoadError):
    """Raised when the requested markdown runbook does not exist."""


class RunbookTooLargeError(RunbookLoadError):
    """Raised when a runbook file exceeds MAX_RUNBOOK_BYTES."""


def list_runbooks(base_dir: Path) -> list[str]:
    """Return sorted relative .md filenames inside base_dir."""
    root = base_dir.resolve()
    if not root.is_dir():
        raise RunbookNotFoundError(f"Runbooks directory does not exist: {root}")

    files = [
        path.relative_to(root).as_posix()
        for path in root.rglob("*.md")
        if path.is_file() and path.resolve().is_relative_to(root)
    ]
    return sorted(files)


def load_runbook(
    base_dir: Path,
    filename: str,
    *,
    max_bytes: int = MAX_RUNBOOK_BYTES,
) -> str:
    """Safely read one markdown runbook inside base_dir as UTF-8 text."""
    cleaned = filename.strip().replace("\\", "/")
    if not cleaned or "\x00" in cleaned:
        raise InvalidRunbookPathError("Runbook filename cannot be empty or contain null bytes.")

    candidate = Path(cleaned)
    if candidate.is_absolute() or candidate.root or candidate.drive:
        raise InvalidRunbookPathError(f"Absolute paths are not allowed: {filename!r}")
    if candidate.suffix.lower() != ".md":
        raise InvalidRunbookPathError(f"Runbook must be a .md file: {filename!r}")

    root = base_dir.resolve()
    target = (root / candidate).resolve()

    # Blocks "../" escapes AND shortcuts (symlinks) pointing outside data/runbooks/.
    if not target.is_relative_to(root):
        raise InvalidRunbookPathError(f"Path escapes runbooks directory: {filename!r}")
    if not target.is_file():
        raise RunbookNotFoundError(f"Runbook not found: {cleaned}")

    size_bytes = target.stat().st_size
    if size_bytes > max_bytes:
        raise RunbookTooLargeError(
            f"Runbook {cleaned!r} is {size_bytes} bytes (limit is {max_bytes})."
        )

    try:
        return target.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise RunbookLoadError(f"Runbook {cleaned!r} is not valid UTF-8 text.") from exc
