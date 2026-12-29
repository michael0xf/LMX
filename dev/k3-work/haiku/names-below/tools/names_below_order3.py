# names_below_order.py (haiku, 29 December 2026): writes the lists for fable_pc from the moved4 reports (rows not moved) into my names-below folder:
#   NAMES-BELOW-ORDER.tsv: rows that are not moved; columns file, table_line, name, kind, text_now, text_path (the line with the leading \ on the naming
#   token, for circles: one of the two names by its path, as opus ruled 29 December), note.
#   METHOD-INPUTS.tsv: rows that name a later declaration in a default of a method input (@( in the line) inside a group that holds a method.
# Reads moved4 reports (read only) and the repository files; writes only the two lists.
import collections
import os
import re

REPO = r"C:\Nyasha_Planet\LMX"
REPORTS = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below\moved4"
OUT = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below"


def read_file(rel):
    with open(os.path.join(REPO, rel.replace("/", os.sep)), encoding="utf-8", errors="surrogateescape", newline="") as f:
        return f.read().split("\n")


def path_form(text, name):
    # the naming token written with the leading backslash (opus: a path through \ is lawful in any direction)
    return re.sub(r"(?<![\\A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])", "\\\\" + name, text, count=1)


def main():
    rows = []
    for root, _, files in os.walk(REPORTS):
        for fn in files:
            if not fn.endswith(".report.tsv"):
                continue
            rel = os.path.relpath(os.path.join(root, fn[: -len(".report.tsv")]), REPORTS).replace("\\", "/")
            with open(os.path.join(root, fn), encoding="utf-8", errors="replace") as f:
                header = None
                for line in f:
                    if header is None:
                        if line.startswith("#"):
                            header = line[1:].strip().split("\t")
                        continue
                    p = line.rstrip("\n").split("\t")
                    d = dict(zip(header, p))
                    if d.get("action") in ("moved", "already-below"):
                        continue
                    rows.append((rel, "", d.get("name", ""), d.get("action", ""), d.get("text", ""), d.get("reason", "")))
    # the text of each row is taken from the report's text column (the scope text, cut to 200 characters)
    order, inputs = [], []
    lines_cache = {}
    for rel, tl, name, action, text, reason in rows:
        if rel not in lines_cache:
            lines_cache[rel] = read_file(rel)
        key = " ".join(text.split())[:40]
        tl = next((str(i + 1) for i, l in enumerate(lines_cache[rel]) if key and key in " ".join(l.split())), "")
        if action == "circle":
            kind = "circle"
            tp = ""
            now = text
            # rewrite the naming token of the group's line that names the declaration below (first match of the name in the text)
            tp = path_form(text, name)
            note = "circle: the name stands below and the declaration names the group back; one name written by its path (opus 29 Dec)"
        elif action == "method":
            kind = "method"
            now = text
            tp = ""
            if "by :" in text:
                inputs.append((rel, tl, name, text))
                continue
            note = "CODE inside a method, or a reference inside a group that holds methods; not moved (opus 29 Dec: methods are not moved; the names are declared above in the method, or the group is a method holder)"
        elif action == "no-line":
            kind = "stale"
            now = text
            tp = ""
            note = "the text of the row is not in the current file: the scope row is stale, nothing to move"
        else:  # not-same-parent
            kind = "code"
            now = text
            tp = ""
            note = "CODE or a reference inside a method holder; the visible declaration is above the line (verified by three independent readings, 29 Dec): not moved"
        order.append((rel, tl, name, kind, now, tp, note))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "NAMES-BELOW-ORDER.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# NAMES-BELOW-ORDER (haiku, 29 December 2026), for fable_pc: rows of the names-below move that are NOT moved.\n")
        f.write("# kind: circle (one name written by its path in text_path), method (a line of a METHOD: not moved), code (CODE outside the level), stale (text not in file).\n")
        f.write("# index-read levels (order read by number) are added by the finder's search (pending): they keep the line and get the path form.\n")
        f.write("file\ttable_line\tname\tkind\ttext_now\ttext_path\tnote\n")
        for r in order:
            f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")
    with open(os.path.join(OUT, "METHOD-INPUTS.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# METHOD-INPUTS (haiku, 29 December 2026), for fable_pc: the default of a method's input names a later declaration (@( in the line); not moved.\n")
        f.write("file\ttable_line\tname\ttext_now\n")
        for r in inputs:
            f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")
    print("NAMES-BELOW-ORDER rows:", len(order), collections.Counter(r[3] for r in order))
    print("METHOD-INPUTS rows:", len(inputs))


if __name__ == "__main__":
    main()
