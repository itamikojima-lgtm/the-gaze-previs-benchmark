# SPDX-License-Identifier: MIT
"""Compare generated keyframe metrics against the archived CSV, not archived pixels."""
import argparse
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "previs/keyframes/camera_and_metrics.csv"

def load(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    output = args.output_dir
    fields, expected = load(ARCHIVE)
    actual_fields, actual = load(output / ARCHIVE.name)
    if fields != actual_fields or len(expected) != 10 or len(actual) != 10:
        raise SystemExit("CSV shape mismatch")
    for index, (ref, got) in enumerate(zip(expected, actual), 1):
        for field in fields:
            if ref[field] == got[field]:
                continue
            try:
                equal = math.isclose(float(ref[field]), float(got[field]),
                                     rel_tol=1e-9, abs_tol=1e-9)
            except (ValueError, TypeError):
                equal = False
            if not equal:
                raise SystemExit(f"Row {index}, {field}: {ref[field]} != {got[field]}")
    for version in ("V293", "V294"):
        images = list((output / version).glob("*.png"))
        if len(images) != 10:
            raise SystemExit(f"{version}: expected 10 PNGs")
    for name in ("comparison_01-05.png", "comparison_06-10.png", "comparison_all.png"):
        if not (output / name).is_file():
            raise SystemExit(f"Missing {name}")
    print("PASS: 10 archived numeric rows, 20 proxy PNGs and 3 contact sheets")
    print("Pixel identity and full-video reproduction are not tested.")

if __name__ == "__main__":
    main()
