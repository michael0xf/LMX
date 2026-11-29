# coder: the expected counts of the checks of the slice P0/MIX A3, read from the expectations files BEFORE the run of
# the candidate (never from its output).
#   p0_same.py reads every SOURCE of the corpus that stands in the expectations in three ways (plain, `flags`, `nodes`):
#   readings = 3 x sources. parser-bounds takes the cases of the file it is given (a source, not an entry).
#   python -I a3_counts.py CORPUS_DIR EXPECTATIONS_BEFORE_THE_SLICE EXPECTATIONS_WITHOUT_PARTS
import json
import os
import sys

corpus, before, without = sys.argv[1:4]


def load(path):
    return json.load(open(path, encoding="utf-8"))


def sources(entries):
    return sorted({e["path"].split("/")[-1] for e in entries
                   if os.path.exists(os.path.join(corpus, e["path"].split("/")[-1]))})


a = load(before)
b = load(without)
sa, sb = sources(a), sources(b)
print("before the slice: entries %d | sources in the corpus %d | readings %d" % (len(a), len(sa), 3 * len(sa)))
print("without the parts cases: entries %d | sources in the corpus %d" % (len(b), len(sb)))
print("sources of the file before the slice that the file without the parts cases does not hold: %d"
      % len(set(sa) - set(sb)))
parts = [e for e in a if "parts" in json.dumps(e)]
print("entries with the property `parts` among the entries before the slice: %d" % len(parts))
