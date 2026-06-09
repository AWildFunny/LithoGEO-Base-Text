"""Split large safetensors files into GitHub LFS-compatible chunks (<2 GiB each)."""
from __future__ import annotations

import argparse
from pathlib import Path

CHUNK_SIZE = 1800 * 1024 * 1024  # 1800 MiB, safely under GitHub 2 GiB limit


def split_file(path: Path, chunk_dir: Path) -> list[Path]:
    chunk_dir.mkdir(parents=True, exist_ok=True)
    parts: list[Path] = []
    with path.open("rb") as src:
        index = 1
        while True:
            data = src.read(CHUNK_SIZE)
            if not data:
                break
            part = chunk_dir / f"{path.name}.part{index:03d}"
            part.write_bytes(data)
            parts.append(part)
            index += 1
    return parts


def main() -> None:
    parser = argparse.ArgumentParser(description="Split safetensors for GitHub LFS upload")
    parser.add_argument("root", nargs="?", default=".", help="Model directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    chunk_dir = root / "weight_chunks"
    targets = sorted(root.glob("model-*.safetensors"))
    if not targets:
        raise SystemExit(f"No safetensors found in {root}")

    for target in targets:
        parts = split_file(target, chunk_dir)
        print(f"{target.name} -> {len(parts)} chunk(s)")


if __name__ == "__main__":
    main()
