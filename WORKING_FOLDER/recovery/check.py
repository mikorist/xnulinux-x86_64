#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Read-only inventory validation, not a build or admission tool."""
import argparse, hashlib, json, re, sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--objects", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    inventory = json.loads((here / "dp296-inputs.json").read_text())
    state = json.loads((here / "dp296-state.json").read_text())
    rows = inventory["inputs"]
    if len(rows) != state["link_inputs"] or inventory["kernel_sha256"] != state["kernel_sha256"] or inventory["checkpoint"] != state["checkpoint"]:
        raise ValueError("inconsistent inventory")
    names = set()
    missing, mismatch = [], []
    for i, row in enumerate(rows):
        name = row["name"]
        if row["index"] != i or not re.fullmatch(r"[A-Za-z0-9_.+-]+", name) or name in (".", "..") or name in names or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) or not isinstance(row["bytes"], int) or row["bytes"] <= 0:
            raise ValueError(f"invalid input {i}")
        names.add(name)
        if args.objects is None:
            continue
        path = args.objects / name
        if path.is_symlink() or not path.is_file():
            missing.append(name)
            continue
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if path.stat().st_size != row["bytes"] or digest != row["sha256"]:
            mismatch.append(name)
    print(f"{state['public_id']}: {len(rows)} ordered inventory entries; metadata valid")
    if args.objects is None:
        print("Objects not checked. No reconstruction or qualification claimed.")
        return 0
    for label, items in (("missing", missing), ("mismatch", mismatch)):
        for name in items:
            print(f"{label}: {name}")
    print(f"matched={len(rows)-len(missing)-len(mismatch)} missing={len(missing)} mismatch={len(mismatch)}")
    return 1 if missing or mismatch else 0

if __name__ == "__main__":
    sys.exit(main())
