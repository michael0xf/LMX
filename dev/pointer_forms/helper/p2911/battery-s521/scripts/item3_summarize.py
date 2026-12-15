# battery-s521 item 3 summarizer -- per row: the observed answer, the Observed block of the interp run
# and of the .expected file, and a short verdict (helper, 5 Dec 2026).
#   python3 -I item3_summarize.py ROWS_DIR FIXTURES_DIR OUT_TSV
import io
import os
import re
import sys

NAMES = [
    "bind_place_required_absent", "bind_place_required_autofilled", "bind_place_required_computed",
    "bind_place_required_connected", "bind_place_required_inline", "bind_place_required_uninit",
    "marks_required_code", "marks_required_data", "marks_required_supplied", "select_required_default",
]


def after_section(text):
    m = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    return m.group(1) if m else text


def observed_lines(text):
    rows = []
    keep = False
    for line in after_section(text).split("\n"):
        if re.match(r"Observed:", line.strip()):
            keep = True
            rows.append(line.strip())
            continue
        if keep:
            rows.append(line.strip())
            if re.match(r"end: Observed", line.strip()):
                break
    return " | ".join(r.replace("  ", " ") for r in rows)


def main():
    rows_dir, fixtures, out = sys.argv[1:4]
    lines = ["name\tpin\tverdict\tobserved interp Observed\texpected Observed\tsame dump"]
    for name in NAMES:
        verdict = io.open(os.path.join(rows_dir, name + ".verdict"), encoding="utf-8").read().strip()
        log = io.open(os.path.join(rows_dir, name, "interp.log"), encoding="utf-8", errors="replace").read()
        expected = io.open(os.path.join(fixtures, name + ".expected"), encoding="utf-8", errors="replace").read()
        pin = "1 1 3" if name == "bind_place_required_absent" else ("1 1 5" if name in ("bind_place_required_inline", "bind_place_required_uninit") else "0 1 0")
        observed = observed_lines(log)
        wanted = observed_lines(expected)
        # the expected file holds the whole AFTER section; compare the extracted Observed blocks
        same = "yes" if observed.replace(" | ", " ").split() == wanted.replace(" | ", " ").split() else "NO"
        lines.append("%s\t%s\t%s\t%s\t%s\t%s" % (name, pin, verdict, observed, wanted, same))
    io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    for line in lines:
        print(line)


main()
