from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Tuple


@dataclass(frozen=True)
class FileInfo:
    relpath: str
    size: int
    sha1: str


def sha1_file(path: Path, chunk_size: int = 1 << 20) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def compute_folder_signature(folder: Path) -> Tuple[int, Tuple[Tuple[str, int, str], ...]]:
    """Create a content signature for a folder.

    The signature includes file relative paths (normalized), sizes and sha1s, sorted.
    Empty folders yield an empty signature with count 0.
    """
    files: List[FileInfo] = []
    for root, _, filenames in os.walk(folder):
        root_p = Path(root)
        for name in filenames:
            p = root_p / name
            try:
                st = p.stat()
            except FileNotFoundError:
                # Ignore transient files
                continue
            rel = str(p.relative_to(folder))
            try:
                digest = sha1_file(p)
            except (OSError, PermissionError):
                # If unreadable, include size and relpath only (makes collision unlikely enough)
                digest = f"unreadable:{st.st_size}"
            files.append(FileInfo(rel, st.st_size, digest))

    files.sort(key=lambda x: x.relpath)
    signature = tuple((fi.relpath, fi.size, fi.sha1) for fi in files)
    return (len(files), signature)


def walk_folders(root: Path) -> Iterator[Path]:
    # One level deep on purpose; recursive would be slower and noisier for big roots
    for p in sorted(root.iterdir()):
        if p.is_dir():
            yield p
