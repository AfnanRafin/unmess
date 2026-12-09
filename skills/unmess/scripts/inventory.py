"""List source files to review without reading their contents."""

import argparse
import json
import os
from pathlib import Path
import stat


EXCLUDED_DIRS = {
    "build", "coverage", "dist", "node_modules", "target", "vendor", "__pycache__",
}
SOURCE_SUFFIXES = {
    ".c", ".cpp", ".cs", ".go", ".h", ".java", ".js", ".jsx", ".kt",
    ".php", ".py", ".rb", ".rs", ".swift", ".ts", ".tsx", ".vue",
}


def is_link(path):
    return path.is_symlink() or path.is_junction()


def inventory(root):
    files = []
    for directory, subdirs, names in os.walk(root):
        parent = Path(directory)
        subdirs[:] = [
            name for name in subdirs
            if name not in EXCLUDED_DIRS and not name.startswith(".")
            and not is_link(parent / name)
        ]
        for name in names:
            path = parent / name
            if name.startswith(".") or path.suffix.lower() not in SOURCE_SUFFIXES:
                continue
            try:
                info = path.lstat()
            except OSError:
                continue
            if stat.S_ISREG(info.st_mode):
                files.append({"path": path.relative_to(root).as_posix(), "bytes": info.st_size})
    return sorted(files, key=lambda entry: (-entry["bytes"], entry["path"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--limit", type=int, default=25)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("root must be a directory")
    if args.limit < 1:
        parser.error("--limit must be positive")
    files = inventory(args.root)
    print(json.dumps({"source_files": len(files), "largest": files[:args.limit]}, indent=2))


if __name__ == "__main__":
    main()
