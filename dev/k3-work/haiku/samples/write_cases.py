#!/usr/bin/env python3
"""write_cases.py OUTDIR   (haiku, 28 December 2026)

Writes the samples of Astra's parser draft as files, one per sample, for the native syntax checker (one start reads all of them):
  NAME.lm2       the sample as the converted copy has it (dev/k3-work/haiku/samples/parser_stream_samples.pending.json)
  old_NAME.lm2   the 9 changed samples as the draft in the checkout has them (the old `***` text of 14 December)
The files hold the exact bytes (NUL bytes included) and go to OUTDIR, outside the repository. OUTDIR/list.txt names them in the
order of the samples (converted first, then the old texts). Prints the counts.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONVERTED = os.path.join(HERE, "parser_stream_samples.pending.json")
ORIGINAL = os.path.join(HERE, "..", "..", "..", "..", "lmx-dev", "redesign", "astra", "parser_stream_samples.pending.json")


def main(argv):
    if len(argv) != 1:
        print("usage: write_cases.py OUTDIR")
        return 2
    out = argv[0]
    os.makedirs(out, exist_ok=True)
    converted = json.load(io.open(CONVERTED, encoding="utf-8"))
    original = json.load(io.open(ORIGINAL, encoding="utf-8"))
    old_by_name = {x["name"]: x["source"] for x in original["samples"]}
    names = []
    for sample in converted["samples"]:
        name, source = sample["name"], sample["source"]
        with io.open(os.path.join(out, name + ".lm2"), "wb") as handle:
            handle.write(source.encode("utf-8"))
        names.append(name)
    changed = [x["name"] for x in converted["samples"] if old_by_name[x["name"]] != x["source"]]
    for name in changed:
        with io.open(os.path.join(out, "old_" + name + ".lm2"), "wb") as handle:
            handle.write(old_by_name[name].encode("utf-8"))
        names.append("old_" + name)
    with io.open(os.path.join(out, "list.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(names) + "\n")
    print("samples %d, changed %d, old texts written %d, files %d" % (len(converted["samples"]), len(changed), len(changed), len(names)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
