# Working tool of coder: the two cases of the fixture resume_empty_line_crlf (each:offsets:13 and 14, with the words
# `waits deep`) are taken out of the expectations together with their print, so that the corrected generator writes them
# anew with the start of the second line of a CRLF file (byte 6, not the byte 5 of the LF fixture). The rule decides:
# the place of a wait is the start of the event the reader waits for, and the first line of the fixture ends by two bytes.
#   python -I fu_fix_entries3.py REPO
import io
import json
import os
import sys

repo = sys.argv[1]
path = repo + "/tests/parser/current/expectations.json"
PRINT = repo + "/tests/parser/current/resume_empty_line_crlf.parts-each-offsets.waits-deep.out"
with io.open(path, encoding="utf-8") as handle:
    data = json.load(handle)
before = len(data)
stale = [e for e in data if e.get("path") == "tests/parser/current/resume_empty_line_crlf.lmx" and "waits" in str(e.get("parts", ""))]
if len(stale) != 2 or sorted(e["parts"] for e in stale) != ["each:offsets:13 waits deep", "each:offsets:14 waits deep"]:
    raise SystemExit("FU-FIX3-REFUSED: %d entries found, expected the two" % len(stale))
if any(e.get("stdout_file") != "tests/parser/current/resume_empty_line_crlf.parts-each-offsets.waits-deep.out" for e in stale):
    raise SystemExit("FU-FIX3-REFUSED: the print of the two entries")
with io.open(PRINT, encoding="utf-8") as handle:
    first = handle.read().split("\n")[0]
if first != "WAIT offset 5 line 2 phase 1 nodes 5":
    raise SystemExit("FU-FIX3-REFUSED: the print does not start with the line written with the offset of the LF fixture: %r" % first)
kept = [e for e in data if e not in stale]
with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(kept, indent=2, ensure_ascii=False) + "\n")
os.remove(PRINT)
print("entries %d -> %d; the print taken away: %s" % (before, len(kept), os.path.basename(PRINT)))
