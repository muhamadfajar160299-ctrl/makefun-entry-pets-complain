"""Ship the sealed pet complaint to the grader's output folder."""

import os
import pathlib

ENTRY = "entry.txt"


def _load():
    folder = pathlib.Path(__file__).resolve().parent
    with open(folder / ENTRY, "rb") as handle:
        blob = handle.read()
    if not blob.strip():
        raise ValueError("entry.txt holds no text")
    return blob


def _store(blob):
    where = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    where.mkdir(parents=True, exist_ok=True)
    target = where / ENTRY
    with open(target, "wb") as handle:
        handle.write(blob)
    os.chmod(target, 0o644)
    if target.stat().st_size != len(blob):
        raise OSError("output entry.txt is incomplete")


def main():
    _store(_load())


if __name__ == "__main__":
    main()
