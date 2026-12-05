"""battery-str08 item 6 — the eleven acceptance-table rows (helper, 4 Dec 2026).

    python3 -I acceptance_probes.py GRAPH CORPUS_DIR PROBES_DIR OUT_ROWS_TSV

The same 29 probes as battery-str07/item10 (next_core_tasks_v3.md :26-38 rows), re-run on one
graph. CORPUS_DIR is tests/parser/current of the snapshot repo; PROBES_DIR holds the four
minimal probes (row2, row3, row8 blank line, row10 no-delimiter) and this battery's D-96
probe (row1_d96_hello.lmx). Each run: `p0 FILE`, light single run; the row records the exit
and the output with the driver banner stripped (raw bytes, NUL-safe).
"""
import subprocess
import sys
from pathlib import Path

BANNER = b"\nl2_eternal_driver:"


def reading(exe, path):
    p = subprocess.run([exe, "0", "entry", "0", "--", "p0", str(path)],
                       capture_output=True, timeout=120)
    out = p.stdout
    cut = out.find(BANNER)
    if cut >= 0:
        out = out[:cut + 1]
    err = b"\n".join(l for l in p.stderr.replace(b"\r\n", b"\n").split(b"\n")
                     if not l.startswith(b"l2_eternal_driver")).strip()
    return p.returncode, out, err


def main():
    exe = sys.argv[1]
    corpus = Path(sys.argv[2])
    probes = Path(sys.argv[3])
    out_rows = Path(sys.argv[4])
    rows = [
        ("row 1 | N=3 double+single", corpus / "quotes_n3.lmx"),
        ("row 1 | N=4 double+single", corpus / "quotes_n4.lmx"),
        ("row 1 | N=80 double+single", corpus / "quotes_n80.lmx"),
        ("row 1 | N=4 D-96 hello", probes / "row1_d96_hello.lmx"),
        ("row 2 | doubles with 4 singles inside", probes / "row2_doubles_with_singles.lmx"),
        ("row 3 | singles with 2 doubles inside", probes / "row3_singles_with_doubles.lmx"),
        ("row 4 | 81 doubles", corpus / "quotes_81_double_refused.lmx"),
        ("row 4 | 81 singles", corpus / "quotes_81_single_refused.lmx"),
        ("row 4 | 81 dashes", corpus / "quotes_dash_81_refused.lmx"),
        ("row 5 | inner N=3 (M=N-1,N,N+1,N+2)", corpus / "quotes_inner_n3.lmx"),
        ("row 5 | inner N=4", corpus / "quotes_inner_n4.lmx"),
        ("row 5 | inner N=80", corpus / "quotes_inner_n80.lmx"),
        ("row 6 | block = N=3", corpus / "quotes_block_n3.lmx"),
        ("row 6 | block = N=4", corpus / "quotes_block_n4.lmx"),
        ("row 6 | block = N=80", corpus / "quotes_block_n80.lmx"),
        ("row 6 | raw * N=3", corpus / "quotes_raw_n3.lmx"),
        ("row 6 | raw * N=4", corpus / "quotes_raw_n4.lmx"),
        ("row 6 | raw * N=80", corpus / "quotes_raw_n80.lmx"),
        ("row 7 | dash markers 3/4/80", corpus / "quotes_dash_lengths.lmx"),
        ("row 8 | code 0", corpus / "quotes_nul.lmx"),
        ("row 8 | backslash", corpus / "quotes_backslash.lmx"),
        ("row 8 | blank line inside", probes / "row8_blank_line_inside.lmx"),
        ("row 9 | quotes_n80 whole (the breaks are item 4)", corpus / "quotes_n80.lmx"),
        ("row 10 | adjacent separated literals", corpus / "quotes_adjacent_separate.lmx"),
        ("row 10 | no delimiter (2 quotes)", probes / "row10_no_delimiter.lmx"),
        ("row 11 | unclosed double", corpus / "quotes_unclosed_double_refused.lmx"),
        ("row 11 | unclosed single", corpus / "quotes_unclosed_single_refused.lmx"),
        ("row 11 | unclosed n80", corpus / "quotes_unclosed_n80_refused.lmx"),
        ("row 11 | field and nested", corpus / "quotes_field_and_nested.lmx"),
    ]
    with open(out_rows, "wb") as tsv:
        for label, path in rows:
            code, out, err = reading(exe, path)
            body = err if code else (out or err)
            tsv.write(("== %s | exit %d\n" % (label, code)).encode())
            tsv.write(body + b"\n")
    print("WROTE", out_rows, "rows", len(rows))


if __name__ == "__main__":
    main()
