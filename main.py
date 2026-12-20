"""Caught Red-Handed: The Guilty Cat - deliver the entry image."""

from pathlib import Path

CHUNK_BYTES = 65536


def stream_copy(source: Path, target: Path) -> int:
    written = 0
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            block = reader.read(CHUNK_BYTES)
            if not block:
                break
            writer.write(block)
            written += len(block)
    return written


def main() -> None:
    here = Path(__file__).resolve().parent
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    total = stream_copy(here / "entry.png", destination / "entry.png")
    print(f"guilty-cat entry delivered: {total} bytes")


if __name__ == "__main__":
    main()
