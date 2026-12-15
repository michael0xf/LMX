# Working tool of coder: the sixteen cases of the follow-up of the slice P0/MIX A2 whose property `parts` was written
# by fu_controls.py without the words `waits deep` (the way of cutting was written again from its cuts and the words
# that followed it were dropped; their prints hold the WAIT blocks) are taken out of the expectations, so that the
# corrected generator writes them anew. The prints are not touched. Nothing else changes.
#   python -I fu_fix_entries.py REPO
import io
import json
import sys

repo = sys.argv[1]
path = repo + "/tests/parser/current/expectations.json"
with io.open(path, encoding="utf-8") as handle:
    data = json.load(handle)
before = len(data)
stale = [e for e in data if "/resume_" in e.get("path", "") and ".waits-deep.out" in e.get("stdout_file", "")
         and "waits" not in str(e.get("parts", ""))]
if len(stale) != 16:
    raise SystemExit("FU-FIX-REFUSED: %d stale entries, expected 16" % len(stale))
kept = [e for e in data if e not in stale]
with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(kept, indent=2, ensure_ascii=False) + "\n")
print("entries %d -> %d; taken out %d:" % (before, len(kept), len(stale)))
for e in stale:
    print("   %s | %r" % (e["path"].split("/")[-1], e["parts"]))
