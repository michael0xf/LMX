"""Classify the rows of the graph set that are red on G2 and outside the regression list of the small fixes, by the
earlier sets they were run on with the input of today (g12_graph_bisect.sh): the last set where the row was green, and
whether the verdict on that set is the verdict of G2.

    python g12_graph_bisect_report.py OUT.md

Sets in order: w3, typed297, k4, k3n, k3n2, k5a (then G2 itself).
"""
import io
import os
import sys

G = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-g1g2-20261125"
SETS = ["w3", "typed297", "k4", "k3n", "k3n2", "k5a"]
ORDER = {"w3": "W3 (комплект Sol 2026-11-24)", "typed297": "typed297 (до K4)", "k4": "K4", "k3n": "K3n, часть 1", "k3n2": "K3n, часть 2", "k5a": "K5a"}


def load(path):
    return io.open(path, encoding="utf-8").read().strip() if os.path.isfile(path) else None


def g2(name):
    for part in (1, 2, 3, 4):
        text = load("%s/graph-rows/part%d/%s.verdict" % (G, part, name))
        if text is not None:
            return text
    return None


def key(text):
    return text.split(" | ")[1:] if " | " in text else [text]


def short(text):
    parts = text.split(" | ")
    return parts[1].replace("interp=", "i=").replace(" native=", " n=").replace(" forced=", " f=") + " " + parts[2].replace("interp:", "i:").replace(" native:", " n:").replace(" forced:", " f:")


def main():
    rows = [l.split("\t") for l in io.open(G + "/graph-red-outside-58.tsv", encoding="utf-8").read().splitlines()[1:] if l.strip()]
    classes = {"green on every earlier set, red from this border (G2 only)": [], "turned red after W3": [], "red on W3 too (the same verdict)": [], "red on W3 too (another verdict)": [], "not finished / not run": []}
    table = []
    for name, kind, source, pin, entry in rows:
        now = g2(name)
        verdicts = dict((s, load("%s/graph-bisect/%s/%s.verdict" % (G, s, name))) for s in SETS)
        if now is None or any(v is None or v.startswith("exit TIMEOUT") for v in verdicts.values()):
            where = "not finished / not run"
            table.append((name, pin, "—", "—", " ".join("%s:%s" % (s, "no verdict" if verdicts[s] is None else "time-out") for s in SETS)))
            classes[where].append(name)
            continue
        green = [s for s in SETS if verdicts[s].startswith("exit 0")]
        same_w3 = key(verdicts["w3"]) == key(now)
        if green and green[-1] == "k5a":
            where = "green on every earlier set, red from this border (G2 only)"
        elif green:
            where = "turned red after W3"
        elif same_w3:
            where = "red on W3 too (the same verdict)"
        else:
            where = "red on W3 too (another verdict)"
        classes[where].append(name)
        last = ORDER[green[-1]] if green else "—"
        first_red = ORDER[SETS[SETS.index(green[-1]) + 1]] if green and green[-1] != "k5a" else ("G2" if green else "W3 и ранее")
        table.append((name, pin, last, first_red, short(now) + (" = W3" if same_w3 else "")))
    with io.open(sys.argv[1], "w", encoding="utf-8", newline="\n") as h:
        h.write("# Красные строки набора графа вне списка регрессии — по комплектам\n\n")
        h.write("58 строк (109 красных на G2 минус 51 со списком регрессии малых правок), вход — фикстуры коммита 02e0aced0, "
                "прогон на шести прежних комплектах (W3, typed297, K4, K3n часть 1, K3n часть 2, K5a).\n\n")
        for title, names in classes.items():
            h.write("## %s: %d\n\n%s\n\n" % (title, len(names), ", ".join("`%s`" % n for n in names)))
        h.write("## Таблица\n\n| строка | pin | зелёна последний раз | красна с | вердикт G2 (режимы; ответы) |\n| --- | --- | --- | --- | --- |\n")
        for name, pin, last, first_red, verdict in table:
            h.write("| `%s` | %s | %s | %s | %s |\n" % (name, pin, last, first_red, verdict))
    for title, names in classes.items():
        print("%3d  %s" % (len(names), title))


if __name__ == "__main__":
    main()
