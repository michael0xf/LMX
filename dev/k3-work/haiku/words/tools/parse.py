# parse.py (haiku, 25 December 2026): joins a batch's native answers (the driver's log) and its interpreter answers (the probe's output)
# with the twins, and writes the table: word, place (the shape of the name in the program), the finder's kernel places of the word,
# the twin's native and interpreter answers, the word's native and interpreter answers, the tool's sentence, and whether either differs.
# Usage: python -I -B parse.py BATCHDIR FINDER_TSV OUTFILE
import io
import re
import sys

LINE = re.compile(r"^(\S+)\s+\| (PASS|FAIL exit (-?\d+), expected (-?\d+)|TCC (.*)|REFUSED (.*))$")
SHAPE_NAME = {"F": "DATA field", "L": "local", "I": "input", "M": "method", "G": "group", "S": "Structure"}


def read(path):
    with io.open(path, encoding="utf-8", errors="replace", newline="") as h:
        return h.read().replace("\r", "").split("\n")


def native(lines):
    res = {}
    for line in lines:
        m = LINE.match(line)
        if not m:
            continue
        case, what = m.group(1), m.group(2)
        if what == "PASS":
            res[case] = ("ran", "0", "")
        elif m.group(3) is not None:
            res[case] = ("ran", m.group(3), "")
        elif m.group(5) is not None:
            res[case] = ("tcc", "", m.group(5))
        else:
            res[case] = ("refused", "", m.group(6))
    return res


def interp(lines):
    res = {}
    case = None
    cur = []
    for line in lines + ["case END"]:
        if line.startswith("case "):
            if case is not None:
                res[case] = cur
            case = line[5:].strip()
            cur = []
        elif line.strip():
            cur.append(line.strip())
    out = {}
    for case, rows in res.items():
        out[case] = interp_answer(rows)
    return out


def interp_answer(rows):
    if not rows:
        return "no output"
    if rows[0].startswith("returned negative"):
        return "returned -" + rows[1] if len(rows) > 1 else rows[0]
    if rows[0].startswith("returned"):
        return rows[0]
    if rows[0] == "refused:" and len(rows) > 1:
        return "refused: " + " / ".join(rows[1:])
    return " / ".join(rows)


def finder_places(path, word):
    hits = []
    with io.open(path, encoding="utf-8", errors="replace") as h:
        next(h)
        for line in h:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 7 and f[5] == "P" and word in re.split(r"[,; ]+", f[6]):
                hits.append(f[0] + ":" + f[1])
    return hits


def main(argv):
    batch, finder, out = argv[1], argv[2], argv[3]
    index = read(batch + "/index.tsv")[1:]
    rows = [r.split("\t") for r in index if r.strip()]
    nat = native(read(batch + "/driver.log"))
    ina = interp(read(batch + "/probe-run.out"))
    twins = {r[2]: r for r in rows if r[4] == "twin"}
    twin_by_shape = {r[2]: r[0] for r in rows if r[4] == "twin"}
    with io.open(out, "w", encoding="utf-8", newline="\n") as h:
        h.write("word\tplace\tfinder_places\ttwin_native\tnative\ttwin_interp\tinterp\tsentence\tdiffers\n")
        for r in rows:
            case, word, shape, exp, kind = r
            if kind != "word":
                continue
            tcase = twin_by_shape[shape]
            tn = nat.get(tcase, ("?", "", ""))
            wn = nat.get(case, ("?", "", ""))
            ti = ina.get(tcase, "no answer")
            wi = ina.get(case, "no answer")
            tns = fmt(tn)
            wns = fmt(wn)
            sentence = wn[2] if wn[0] in ("refused", "tcc") else ""
            differs = []
            if wns != tns:
                differs.append("native")
            if wi != ti:
                differs.append("interp")
            places = finder_places(finder, word)
            h.write("\t".join([word, SHAPE_NAME[shape] + " (" + shape + ")", str(len(places)) + " " + " ".join(places[:3]),
                               tns, wns, ti, wi, sentence, ",".join(differs) or "no"]) + "\n")
    print("wrote", out)


def fmt(a):
    if a[0] == "ran":
        return "ran " + a[1]
    if a[0] == "tcc":
        return "TCC " + a[2]
    if a[0] == "refused":
        return "REFUSED"
    return "?"


if __name__ == "__main__":
    main(sys.argv)
