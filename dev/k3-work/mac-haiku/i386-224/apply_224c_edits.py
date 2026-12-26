#!/usr/bin/env python3
"""Apply the edits of the i386 224 audit (JSON files written by the reviewers) to a kernel folder.

Each file is {"group": "...", "edits": [{"id", "file", "old", "new", "why"}]}. Edits are applied in the order of the files and of their
lists. For each edit:
  - if its `new` text is already in the file, it was applied before: skipped (so a second run changes nothing);
  - else if its `old` text occurs exactly once, it is replaced;
  - else the whole run is refused and nothing is written (all files are checked in memory first).

Usage: python3 -B apply_224c_edits.py KERNEL_DIR EDITS.json [EDITS.json ...]
Exit 0 when every edit is applied or already present; 2 when any edit is refused.
"""
import json
import sys
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    texts = {}
    log = []
    refused = []
    for name in sys.argv[2:]:
        data = json.loads(Path(name).read_text(encoding="utf-8"))
        for edit in data.get("edits", []):
            file_name = edit["file"]
            if file_name not in texts:
                texts[file_name] = (kernel / file_name).read_text(encoding="utf-8")
            text = texts[file_name]
            old, new, eid = edit["old"], edit["new"], edit["id"]
            if new and new in text:
                log.append(f"skip {eid} ({file_name}): already present")
                continue
            count = text.count(old)
            if count != 1:
                refused.append(f"REFUSED {eid} ({file_name}): the old text occurs {count} times")
                continue
            texts[file_name] = text.replace(old, new, 1)
            log.append(f"applied {eid} ({file_name})")
    for line in log:
        print(line)
    if refused:
        for line in refused:
            print(line, file=sys.stderr)
        print("nothing written: some edits refused", file=sys.stderr)
        sys.exit(2)
    for file_name, text in texts.items():
        (kernel / file_name).write_text(text, encoding="utf-8")
    print(f"done: {sum(1 for x in log if x.startswith('applied'))} applied, {sum(1 for x in log if x.startswith('skip'))} skipped")


if __name__ == "__main__":
    main()
