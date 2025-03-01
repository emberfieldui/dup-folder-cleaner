from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

from .core import compute_folder_signature, walk_folders


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="dupclean",
        description="Find duplicate folders by content signature",
    )
    parser.add_argument("root", type=Path, help="Root directory to scan (one level)")
    parser.add_argument(
        "--print-rm",
        action="store_true",
        help="Print safe 'rm -rf' commands (not executed)",
    )
    args = parser.parse_args(argv)

    if not args.root.exists() or not args.root.is_dir():
        parser.error("root must be an existing directory")

    sig_map: Dict[Tuple[int, tuple], List[Path]] = defaultdict(list)
    for folder in walk_folders(args.root):
        sig = compute_folder_signature(folder)
        sig_map[sig].append(folder)

    dup_groups = [v for v in sig_map.values() if len(v) > 1]
    if not dup_groups:
        print("No duplicate folders found.")
        return 0

    print(f"Found {len(dup_groups)} duplicate group(s):")
    for i, group in enumerate(dup_groups, 1):
        print(f"\nGroup {i} ({len(group)} copies):")
        for p in group:
            print(f"  - {p}")
        if args.print_rm:
            keep = min(group, key=lambda p: (len(str(p)), str(p)))
            print("  Suggested removals:")
            for p in group:
                if p != keep:
                    print(f"    rm -rf -- {p}")

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

