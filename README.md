# dup-folder-cleaner

Small solo utility to scan a target directory tree and find duplicate folders by comparing their contents (filenames, sizes, and hashes). Includes a dry-run report and a CLI that can optionally print shell commands to help you clean up manually.

Why: I keep ending up with scattered backups from old drives. This helps spot duplicated album folders without deleting anything automatically.

Status: work-in-progress. CLI first, then some tests and extra options.

Quickstart

- Install (editable): `pip install -e .`
- Scan one level of folders: `dupclean /path/to/albums`
- Print suggested deletions (not executed): `dupclean /path --print-rm`

Notes

- It only compares immediate subfolders under the root. That’s intentional to keep it fast for large media roots.
- I don’t auto-delete; I prefer to eyeball the printed commands.
