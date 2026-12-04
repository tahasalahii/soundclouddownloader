import os
from pathlib import Path


def cleanup_track_files(file_path: str | Path | None) -> None:
    if not file_path:
        return

    path = Path(file_path)
    if path.exists() and path.is_file():
        path.unlink(missing_ok=True)

    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        thumb_path = path.with_suffix(ext)
        if thumb_path.exists() and thumb_path.is_file():
            thumb_path.unlink(missing_ok=True)


def ensure_dir(directory: str | Path) -> Path:
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    if not os.access(path, os.W_OK):
        raise PermissionError(f"Directory is not writable: {path}")
    return path
