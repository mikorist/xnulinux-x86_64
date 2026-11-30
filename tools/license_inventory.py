#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Read-only tracked-file triage; not license clearance."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
paths = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).split(b"\0")
rows = []
for raw in sorted(set(paths) - {b""}):
    name = raw.decode("utf-8", "surrogateescape")
    path = root / name
    if path.is_symlink() or not path.is_file():
        rows.append({"path": name, "status": "REVIEW_NONREGULAR"})
        continue
    data = path.read_bytes()
    markers = []
    clue = False
    if b"\0" not in data:
        text = data.decode("utf-8", "replace")
        for line in text.splitlines():
            m = re.match(r"^\s*(?:(?://|#|/\*+|\*|<!--|;|--|%)\s*)?SPDX-License-Identifier:\s*(.+?)\s*(?:\*/|-->)?\s*$", line)
            if m:
                markers.append(m.group(1).strip())
        clue = bool(re.search(r"(?im)\b(?:copyright|SPDX-FileCopyrightText)\b", text))
    rows.append({"path": name, "sha256": hashlib.sha256(data).hexdigest(),
                 "spdx_marker_clues": sorted(set(markers)), "copyright_clue": clue,
                 "status": "MARKER_REVIEW_REQUIRED" if markers else "NO_MARKER_REVIEW_REQUIRED"})
counts = {}
for row in rows:
    counts[row["status"]] = counts.get(row["status"], 0) + 1
print(json.dumps({"scope": "tracked working-tree files; not dependency SBOM or legal clearance",
                  "counts": counts, "files": rows}, indent=2, ensure_ascii=True))
