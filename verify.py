"""Verify the complete archived payload with the Python standard library."""

from hashlib import file_digest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify():
    expected = {}
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if name in expected:
            raise ValueError(f"duplicate entry {name}")
        expected[name] = digest
    found = {p.relative_to(ROOT).as_posix() for p in (ROOT / "docs").rglob("*") if p.is_file()}
    if found != expected.keys():
        raise ValueError(f"missing or extra paths {sorted(found ^ expected.keys())}")
    for name, digest in expected.items():
        path = ROOT / name
        with path.open("rb") as f:
            if path.is_symlink() or file_digest(f, "sha256").hexdigest() != digest:
                raise ValueError(f"changed file {name}")
    print(f"Verified {len(expected)} archived files.")


if __name__ == "__main__":
    verify()
