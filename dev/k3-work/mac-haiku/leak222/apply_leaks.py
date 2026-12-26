#!/usr/bin/env python3
"""Lays the verified leak edits (edits.json, the map of workflow wf_3e873846-8ea) over the kernel/ folder of a copy of kernel-3.

Every old text is checked to occur exactly once, in the file as it stands when its edit is applied; a refusal writes nothing.
Usage: python3 -B dev/k3-work/mac-haiku/leak222/apply_leaks.py KERNEL_DIR   (the kernel/ folder of a copy, the one that holds walk.lm2)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    if len(sys.argv) != 2:
        print("usage: apply_leaks.py KERNEL_DIR (the kernel/ folder of a copy, the one that holds walk.lm2)", file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    edits = json.loads((HERE / "edits.json").read_text(encoding="utf-8"))
    texts = {}
    for e in edits:
        if e["file"] not in texts:
            texts[e["file"]] = (kernel / e["file"]).read_text(encoding="utf-8")
        count = texts[e["file"]].count(e["old"])
        if count != 1:
            print(f"REFUSED {e['row']} #{e['edit']} {e['file']}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
        texts[e["file"]] = texts[e["file"]].replace(e["old"], e["new"], 1)
        print(f"applied {e['row']} #{e['edit']} to {e['file']}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    print(f"done: {len(edits)} edits over {len(texts)} files")


if __name__ == "__main__":
    main()
