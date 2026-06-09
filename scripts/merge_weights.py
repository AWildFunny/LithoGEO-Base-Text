"""Merge weight_chunks back into original safetensors filenames."""
from __future__ import annotations

import argparse
from pathlib import Path


def merge_file(chunk_dir: Path, filename: str, output_dir: Path) -> Path:
    parts = sorted(chunk_dir.glob(f"{filename}.part*"))
    if not parts:
        raise FileNotFoundError(f"No chunks found for {filename}")

    output = output_dir / filename
    with output.open("wb") as dst:
        for part in parts:
            dst.write(part.read_bytes())
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge safetensor chunks after clone")
    parser.add_argument("root", nargs="?", default=".", help="Model directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    chunk_dir = root / "weight_chunks"
    if not chunk_dir.is_dir():
        raise SystemExit(f"Missing chunk directory: {chunk_dir}")

    names = sorted({p.name.rsplit(".part", 1)[0] for p in chunk_dir.glob("*.part*")})
    for name in names:
        out = merge_file(chunk_dir, name, root)
        print(f"Restored {out.name} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
