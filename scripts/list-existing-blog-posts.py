#!/usr/bin/env python3
"""Print URL paths for already-checked-in public article directories only."""
import argparse
from pathlib import Path


def post_paths(root):
    post_root = root / "blog" / "post"
    return sorted("/" + page.relative_to(root).parent.as_posix() + "/"
                  for page in post_root.glob("*/index.html")
                  if page.is_file() and not page.is_symlink() and not page.parent.is_symlink())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    inputs = parser.parse_args()
    for path in post_paths(inputs.root):
        print(path)


if __name__ == "__main__":
    main()
