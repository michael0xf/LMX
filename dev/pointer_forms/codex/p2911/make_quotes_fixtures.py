"""Create the raw-string delimiter fixtures (quotes_*.lmx) and their norm expectations.

    python -I -B dev/pointer_forms/codex/p2911/make_quotes_fixtures.py

Working layer of the triple-quotes task (next_core_tasks_v3.md#triple-quotes-parser-first-20261204).
Rule (one rule for the three raw forms): N is the whole opening run of equal
delimiter signs (quote " or ', sign =, sign *), 3 <= N <= 80; a run of exactly N
same signs closes; an inner run M > N stays content and its value loses one sign
(M - 1); a run M <= N is kept whole; a run longer than 80 refuses at the length
boundary without being split. Inside, any character including code 0 is content;
the backslash is an ordinary character. The = and * fences are pure lines in
column 0, the closing fence has the same length; the dash level marker is 3-80.

The tree atoms keep the source text as written (the opening run is part of the
atom text, so N is read from the atom itself; no new fields). The M > N reduction
belongs to the value at decode. Expectations are norm-derived records; the first
production print is candidate linux-str08 (4 December 2026), and the records are
that parser's print (the two nested lines of quotes_field_and_nested got the
dump's wrapping quotes at the review, coder, K14).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FIXTURES = ROOT / "tests/parser/current"
EXPECTATIONS = FIXTURES / "expectations.json"

D = '"'
S = "'"


def run(kind, n):
    return kind * n


AUTHORITY = ("Norm-derived record of next_core_tasks_v3.md#triple-quotes-parser-first-20261204 "
             "(acceptance table; docs/spec/LMX_grammar.en.md#raw-quotes): the whole opening run selects N, "
             "3 <= N <= 80; exactly N same quotes close; an inner run M > N stays content and its value "
             "loses one character (M - 1); a run M <= N is kept whole. First production print: candidate "
             "linux-str08 (4 December 2026); the record is the print of that parser. The tree atom keeps the "
             "source text as written; the value is the decoded string.")


def field_tree(entries):
    """entries: list of (head, atom_or_None, extra_lines, body_count). Returns the printed tree."""
    lines = [f"structure fields={len(entries)}"]
    for head, atom, extra, body in entries:
        lines.append(f'  frame head="{head}" body=structure fields={body}')
        if atom is not None:
            lines.append(f'    atom "{atom}"')
        lines.extend(extra)
    return "\n".join(lines) + "\n"


def str_field(head, atom):
    return (head, atom, [], 1)


def group_field(head, lines, body):
    return (head, None, lines, body)


# --- string fixtures -------------------------------------------------------

def inner_file(n, kind):
    """Fields for inner runs M = N-1, N (closes), N+1, N+2, both quote kinds."""
    other = S if kind == D else D
    x = "x"
    y = "y"
    return [
        str_field("a", run(kind, n) + x + run(kind, n - 1) + y + run(kind, n)),
        str_field("b", run(kind, n) + x + run(kind, n)),
        str_field("cont", "1"),
        str_field("d", run(kind, n) + x + run(kind, n + 1) + y + run(kind, n)),
        str_field("e", run(kind, n) + x + run(kind, n + 2) + y + run(kind, n)),
        str_field("f", run(other, n) + x + run(other, n - 1) + y + run(other, n)),
        str_field("g", run(other, n) + x + run(other, n)),
        str_field("h", run(other, n) + x + run(other, n + 1) + y + run(other, n)),
        str_field("i", run(other, n) + x + run(other, n + 2) + y + run(other, n)),
    ]


def inner_text(n, kind):
    lines = []
    for head, atom, _, _ in inner_file(n, kind):
        lines.append(f"{head}: {atom}")
    return "\n".join(lines) + "\n"


CASES = []

CASES.append(("quotes_n3.lmx",
              'x: """abc"""\ny: \'\'\'abc\'\'\'\n',
              field_tree([str_field("x", '"""abc"""'), str_field("y", "'''abc'''")]),
              AUTHORITY + " Cases N = 3 of both quote kinds close at a run of three."))

CASES.append(("quotes_n4.lmx",
              'x: """"abc""""\ny: \'\'\'\'abc\'\'\'\'\n',
              field_tree([str_field("x", '""""abc""""'), str_field("y", "''''abc''''")]),
              AUTHORITY + " Case N = 4 of both quote kinds, the D-96 shape \"\"\"\"hello\"\"\"\"."))

CASES.append(("quotes_n80.lmx",
              f"x: {run(D, 80)}abc{run(D, 80)}\ny: {run(S, 80)}abc{run(S, 80)}\n",
              field_tree([str_field("x", run(D, 80) + "abc" + run(D, 80)),
                          str_field("y", run(S, 80) + "abc" + run(S, 80))]),
              AUTHORITY + " Case N = 80 of both quote kinds closes at a run of eighty."))

for n in (3, 4, 80):
    text = inner_text(n, D)
    entries = inner_file(n, D)
    CASES.append((f"quotes_inner_n{n}.lmx", text, field_tree(entries),
                  AUTHORITY + f" Inner runs M = N-1, N, N+1, N+2 for N = {n}: M = N closes (the cont field "
                  "proves the parse continues), longer runs stay content with a value of M - 1; "
                  "both quote kinds."))

CASES.append(("quotes_81_double_refused.lmx",
              f"x: {run(D, 81)}abc\n",
              None,
              AUTHORITY + " An opening run of 81 double quotes refuses at the length boundary; the run is "
              "not split into a delimiter and content. The diagnostic code mirrors the = and * fence "
              "boundary refusal (23) and the position of the run start; the code of the quote-form "
              "boundary is pinned at the first production run."))

CASES.append(("quotes_81_single_refused.lmx",
              f"x: {run(S, 81)}abc\n",
              None,
              AUTHORITY + " An opening run of 81 single quotes refuses at the length boundary, as the "
              "double-quote form; see quotes_81_double_refused."))

CASES.append(("quotes_unclosed_double_refused.lmx",
              'x: """abc\n',
              None,
              AUTHORITY + " A string with no closing run refuses (diagnostic 4, unterminated python-like "
              "string literal, at the start of the string)."))

CASES.append(("quotes_unclosed_single_refused.lmx",
              "x: '''abc\n",
              None,
              AUTHORITY + " A single-quote string with no closing run refuses (diagnostic 4), as the "
              "double-quote form."))

CASES.append(("quotes_unclosed_n80_refused.lmx",
              f"x: {run(D, 80)}abc\n",
              None,
              AUTHORITY + " An N = 80 string with no closing run of eighty refuses (diagnostic 4); a "
              "shorter run does not close a long delimiter."))

CASES.append(("quotes_table_examples.lmx",
              'x: """\'\'\'\'text"""\ny: \'\'\'text""\'\'\'\n',
              field_tree([str_field("x", '"""\'\'\'\'text"""'), str_field("y", "'''text\"\"'''")]),
              AUTHORITY + " The two examples of the acceptance table: \"\"\"''''text\"\"\" is one string with "
              "the value ''''text and '''text\"\"''' is one string with the value text\"\"; the quotes of "
              "the other kind are kept whole."))

CASES.append(("quotes_adjacent_separate.lmx",
              'x: "a" "b"\n',
              field_tree([group_field("x", ['    atom ""a""', '    atom ""b""'], 2)]),
              AUTHORITY + " Ordinary string literals keep their delimiters and stay separate elements; "
              "only a consumer joins values (the author's example in the plan task)."))

CASES.append(("quotes_backslash.lmx",
              'x: """a\\b\\c"""\ny: \'\'\'a\\b\\c\'\'\'\n',
              field_tree([str_field("x", '"""a\\b\\c"""'), str_field("y", "'''a\\b\\c'''")]),
              AUTHORITY + " The backslash is an ordinary character of a raw string in both quote kinds; "
              "it escapes nothing."))

CASES.append(("quotes_nul.lmx",
              'x: """a\x00b"""\n',
              field_tree([str_field("x", '"""a\x00b"""')]),
              AUTHORITY + " Code 0 inside the string is ordinary content written as the byte itself; the "
              "expectation carries it as the JSON escape \\u0000, which the suite compares by byte count."))

CASES.append(("quotes_field_and_nested.lmx",
              'D: (\n    x: """s"""\n    y: \'\'\'t\'\'\'\n)\nz: """u"""\n',
              field_tree([group_field("D", ["    structure fields=2",
                                            '      frame head="x" body=structure fields=1',
                                            '        atom """"s""""',
                                            '      frame head="y" body=structure fields=1',
                                            "        atom \"'''t'''\""], 1),
                          str_field("z", '"""u"""')]),
              AUTHORITY + " Strings among fields and in a nested form: after a correct close the parse "
              "continues in the surrounding structure."))

# --- block text = ----------------------------------------------------------

def block_file(n):
    equals = "=" * n
    lines = ["doc:", equals, "line one", "=" * (n - 1), "=" * (n + 1), "=" * (n + 2), equals, "end: doc"]
    return "\n".join(lines) + "\n"


for n in (3, 4, 80):
    content = "line one\n" + "\n".join("=" * m for m in (n - 1, n + 1, n + 2))
    tree = field_tree([group_field("doc", [f'    atom "{content}"',
                                           '    Tail cutter trailer spelling="end" fields=1',
                                           '      atom "doc"'], 1)])
    CASES.append((f"quotes_block_n{n}.lmx", block_file(n), tree,
                  AUTHORITY + f" Block text with N = {n}: the inner pure lines M = N-1, N+1, N+2 stay "
                  "content (the value keeps M - 1 signs) and never close; only the pure line of exactly "
                  "N signs closes; the closing fence is required."))

# --- raw comment * ---------------------------------------------------------

def raw_file(n):
    stars = "*" * n
    lines = ["a: 1", stars, "text", "*" * (n - 1), "*" * (n + 1), "*" * (n + 2), stars, "b: 2"]
    return "\n".join(lines) + "\n"


for n in (3, 4, 80):
    tree = field_tree([str_field("a", "1"), str_field("b", "2")])
    CASES.append((f"quotes_raw_n{n}.lmx", raw_file(n), tree,
                  AUTHORITY + f" File raw comment with N = {n}: the inner pure lines M = N-1, N+1, N+2 stay "
                  "comment content and never close it; only the pure line of exactly N signs closes. The "
                  "comment is not part of this P0 tree print; the fields around it prove the fences."))

# --- dash level marker -----------------------------------------------------

CASES.append(("quotes_dash_lengths.lmx",
              "D: (\n    Point:\n        int: x 4\n    ---\n    Mid:\n        int: m 1\n    ----\n"
              "    Tail:\n        int: t 9\n    " + "-" * 80 + "\n    int: y 2\n)\n",
              field_tree([group_field("D", ["    structure fields=4",
                                       '      frame head="Point" body=structure fields=1',
                                       '        frame head="int" body=structure fields=2',
                                       '          atom "x"',
                                       '          atom "4"',
                                       '      frame head="Mid" body=structure fields=1',
                                       '        frame head="int" body=structure fields=2',
                                       '          atom "m"',
                                       '          atom "1"',
                                       '      frame head="Tail" body=structure fields=1',
                                       '        frame head="int" body=structure fields=2',
                                       '          atom "t"',
                                       '          atom "9"',
                                       '      frame head="int" body=structure fields=2',
                                       '        atom "y"',
                                       '        atom "2"'], 1)]),
              AUTHORITY + " The dash level marker holds lengths 3, 4 and 80 and closes levels by the "
              "trailer rules; 80 is the last valid length."))

CASES.append(("quotes_dash_81_refused.lmx",
              "x: 1\n" + "-" * 81 + "\ny: 2\n",
              None,
              AUTHORITY + " A dash fence of 81 refuses (diagnostic 25, dash delimiter fence length "
              "exceeds 80 characters, at the fence line and its first column)."))


# --- write -----------------------------------------------------------------

def main():
    existing = {entry["path"] for entry in json.loads(EXPECTATIONS.read_text(encoding="utf-8"))}
    made = []
    for name, text, tree, authority in CASES:
        path = FIXTURES / name
        if path.exists():
            sys.exit(f"refusing to overwrite an existing fixture: {path}")
        rel = f"tests/parser/current/{name}"
        if rel in existing:
            sys.exit(f"expectations already hold a record for {rel}")
        path.write_bytes(text.encode("utf-8"))
        refused = tree is None
        entry = {"path": rel, "exit": 1 if refused else 0, "authority": authority}
        if refused:
            entry["diagnostic"] = {
                "quotes_81_double_refused.lmx": "23@1:4",
                "quotes_81_single_refused.lmx": "23@1:4",
                "quotes_unclosed_double_refused.lmx": "4@1:4",
                "quotes_unclosed_single_refused.lmx": "4@1:4",
                "quotes_unclosed_n80_refused.lmx": "4@1:4",
                "quotes_dash_81_refused.lmx": "25@2:1",
            }[name]
        else:
            entry["stdout_exact"] = tree
        made.append(entry)

    data = json.loads(EXPECTATIONS.read_text(encoding="utf-8"))
    data.extend(made)
    EXPECTATIONS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {len(made)} fixtures and {len(made)} expectation records; total records {len(data)}")


if __name__ == "__main__":
    main()
