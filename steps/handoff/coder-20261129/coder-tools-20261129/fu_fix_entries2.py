# Working tool of coder: the three cases of the follow-up of the slice P0/MIX A2 whose property `parts` was written by
# fu_controls.py without the word `deep` (the same fault of the generator as for the sixteen cases with `waits`: the way
# of cutting was written again from its cuts and the word that followed it was dropped) are taken out of the
# expectations: the corrected generator has already written them anew with the word. The prints are not touched.
#   python -I fu_fix_entries2.py REPO
import io
import json
import sys

repo = sys.argv[1]
path = repo + "/tests/parser/current/expectations.json"
with io.open(path, encoding="utf-8") as handle:
    data = json.load(handle)
before = len(data)
STALE = {("tests/parser/current/resume_long_prefix.lmx", "each:offsets:7,307,308"),
         ("tests/parser/current/resume_long_depth.lmx", "each:offsets:307,308"),
         ("tests/parser/current/resume_split_depth.lmx", "each:offsets:7,47,48")}
NEW = {("tests/parser/current/resume_long_prefix.lmx", "each:offsets:7,307,308 deep"),
       ("tests/parser/current/resume_long_depth.lmx", "each:offsets:307,308 deep"),
       ("tests/parser/current/resume_split_depth.lmx", "each:offsets:7,47,48 deep")}
have = [(e.get("path"), e.get("parts")) for e in data]
if not all(item in have for item in NEW):
    raise SystemExit("FU-FIX2-REFUSED: the corrected entries are not all in the expectations")
stale = [e for e in data if (e.get("path"), e.get("parts")) in STALE]
if len(stale) != 3:
    raise SystemExit("FU-FIX2-REFUSED: %d stale entries, expected 3" % len(stale))
kept = [e for e in data if e not in stale]
with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(kept, indent=2, ensure_ascii=False) + "\n")
print("entries %d -> %d; taken out %d:" % (before, len(kept), len(stale)))
for e in stale:
    print("   %s | %r" % (e["path"].split("/")[-1], e["parts"]))
