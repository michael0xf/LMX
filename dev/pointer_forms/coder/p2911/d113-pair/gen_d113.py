# coder, 5 Dec 2026. Scratch (build2): what does the group `(int: member N)` evaluate to on the interpreter, and through which
# receiver forms does it pass? (D-113: the package expects `ordinary_type_refusal` for a Structure actual at an int input;
# linux-s5-23..25 admit it and the call returns N.) Entry route: a wrapper body assigns a structural call's result to a place.
# Observations only -- no expectation is fitted: the rule question (a group with one int field is a Structure value or the int) is
# what these runs inform.   python -I -B gen_d113.py
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "d113"
OUT.mkdir(exist_ok=True)

HEAD = (
    "Observed:\n"
    "    int: seen 0\n"
    "\n"
)


def prog(records: str, call: str) -> str:
    return (
        HEAD + records
        + "Seen:\n    int: value -1\n\nWrap:\n    five:\n        Seen\\value := " + call + "\n"
    )


FORMS = {
    # a: a plain fn with an int formal takes the group as a POSITIONAL actual
    "a_positional": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id((int: member 9))",
    ),
    # b: the same, a NAMED actual
    "b_named": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id(v := (int: member 8))",
    ),
    # c: an int literal in the group's place -- the control
    "c_literal": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id(7)",
    ),
    # d: a group whose one field is NOT the receiver's type (a char field for an int input)
    "d_char_field": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id(v := (char: member 65))",
    ),
    # e: a group with TWO int fields
    "e_two_fields": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id(v := (int: a 3; int: b 4))",
    ),
    # f: a group with a differently named head: a Structure `S` with one int field
    "f_s_head": (
        "fn: id (int: v) int\n    return: v\n\n",
        "id(v := (S: member 6))",
    ),
    # g: the same group into a CHAR formal (the package measured a refusal here)
    "g_char_receiver": (
        "fn: idc (char: v) int\n    return: v\n\n",
        "idc(v := (int: member 66))",
    ),
    # h: the group as the written value of a local of a method, returned
    "h_local_initializer": (
        "fn: loc () int\n    int: y (int: member 5)\n    return: y\n\n",
        "loc()",
    ),
}
rows = []
for name, (records, call) in FORMS.items():
    (OUT / (name + ".lm2")).write_text(prog(records, call), encoding="utf-8", newline="\n")
    rows.append(name + "\tWrap\\five\t-\tSeen\tvalue")
(OUT / "rows.tsv").write_text("".join(r + "\n" for r in rows), encoding="utf-8", newline="\n")
print("probes:", len(FORMS))
