"""Summarize a K4 regression run: rows green on the baseline, red on the baseline, images equal or not.

    python k4_reg_summary.py LIST.tsv OUT_ROOT

For every row of the list the verdict files of both sets are read. A row is GREEN when the tool exit is 0 in both
sets, RED-BASE when it is not 0 on the baseline (whatever the candidate does, its verdict line must be the same),
REGRESSED when green on the baseline and not on the candidate, FIXED when the opposite. Images (native and forced
p.lm1) are compared for the GREEN rows. Exit 1 when a row is REGRESSED or a RED-BASE row changed its verdict.
"""
import io
import os
import sys


def read(path):
    if not os.path.isfile(path):
        return None
    return io.open(path, encoding="utf-8").read().strip()


def main():
    out_root = sys.argv[2]
    groups = {"GREEN": [], "RED-BASE": [], "REGRESSED": [], "FIXED": [], "CHANGED-RED": []}
    images = {"equal": [], "differ": []}
    for line in io.open(sys.argv[1], encoding="utf-8").read().splitlines()[1:]:
        name, kind, source, pin, entry = line.split("\t")
        base = read("%s/baseline/%s.verdict" % (out_root, name))
        cand = read("%s/candidate/%s.verdict" % (out_root, name))
        if base is None or cand is None:
            groups["RED-BASE"].append((name, kind, "NOT RUN"))
            continue
        green_base = base.startswith("exit 0")
        green_cand = cand.startswith("exit 0")
        if green_base and green_cand:
            groups["GREEN"].append((name, kind, source))
            native = base.split("native ")[1].split(" ")[0] == cand.split("native ")[1].split(" ")[0]
            forced = base.split("forced ")[1] == cand.split("forced ")[1]
            images["equal" if native and forced else "differ"].append((name, kind, source))
        elif green_base and not green_cand:
            groups["REGRESSED"].append((name, kind, cand))
        elif not green_base and green_cand:
            groups["FIXED"].append((name, kind, base))
        else:
            same = base.split("|", 1)[1] == cand.split("|", 1)[1]
            groups["RED-BASE"].append((name, kind, base.split("|", 1)[1].strip()))
            if not same:
                groups["CHANGED-RED"].append((name, base, cand))
    for key in ("GREEN", "REGRESSED", "FIXED"):
        print("%s %d" % (key, len(groups[key])))
        for item in groups[key][:40]:
            print("   ", " | ".join(str(part)[:150] for part in item))
    print("RED-BASE %d (red on the accepted baseline before K4)" % len(groups["RED-BASE"]))
    for name, kind, verdict in groups["RED-BASE"]:
        print("    %-40s %-6s %s" % (name, kind, verdict[:70]))
    print("CHANGED-RED %d" % len(groups["CHANGED-RED"]))
    for item in groups["CHANGED-RED"]:
        print("   ", item)
    print("images of GREEN rows: equal %d, differ %d" % (len(images["equal"]), len(images["differ"])))
    by_source = {}
    for name, kind, source in images["differ"]:
        key = source.split(" (")[0].split(",")[0]
        by_source[key] = by_source.get(key, 0) + 1
    print("   differ by source:", by_source)
    for name, kind, source in images["differ"]:
        print("    DIFFER %-40s %-6s %s" % (name, kind, source))
    raise SystemExit(1 if groups["REGRESSED"] or groups["CHANGED-RED"] else 0)


if __name__ == "__main__":
    main()
