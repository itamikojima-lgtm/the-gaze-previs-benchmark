# SPDX-License-Identifier: MIT
"""Verify exact bytes and manifest coverage for tracked files (including staged additions)."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "SHA256SUMS"

def tracked():
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    return sorted(set(raw.decode("utf-8").split("\0")) - {"", MANIFEST})

def digest(path):
    h = hashlib.sha256()
    with (ROOT / path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    paths = tracked()
    if args.write:
        with (ROOT / MANIFEST).open("w", encoding="utf-8", newline="\n") as out:
            for path in paths:
                out.write(f"{digest(path)}  {path}\n")
        print(f"Wrote {len(paths)} checksums")
        return
    entries = {}
    for line in (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match or match[2] in entries:
            raise SystemExit(f"Invalid or duplicate manifest entry: {line}")
        entries[match[2]] = match[1]
    missing = sorted(set(paths) - entries.keys())
    extra = sorted(entries.keys() - set(paths))
    if missing or extra:
        raise SystemExit(f"Manifest coverage mismatch: missing={missing}, extra={extra}")
    bad = [p for p in paths if digest(p) != entries[p]]
    if bad:
        raise SystemExit(f"Checksum mismatch: {bad}")
    print(f"PASS: {len(paths)} tracked files verified")

if __name__ == "__main__":
    main()
