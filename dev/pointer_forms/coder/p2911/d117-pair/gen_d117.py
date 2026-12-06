# coder, 5 Dec 2026. The probe pair of D-117 (a bare declaration -- and a parenthesized reference -- as an actual of a
# Structure-model input answers 3; steps/defects.md, D-117). The wide-row form: a wrapper record, the entry Wrap\five, the
# place Seen\value at the sentinel, the counter Observed\entered. Regenerates the probes beside this file:
#   python -I -B gen_d117.py            (cwd = anywhere)
# Expectations by the rule (docs/spec/kernel-implementation.en.md#declaration-arguments: a supplied declaration is an
# ordinary Structure actual under the ordinary admission of the formal), written before any run:
#   a1_bare_positional           use(int: x 7) for `@: value Q`               -> 7 (today 3): the input is the written form, value\x = 7
#   a2_bare_named                use(value := int: x 7)                      -> 7 (today 3)
#   a3_group_reference           use((Q))                                    -> 0 (today 3): the group of a name is the name -- the reference to Q, value\x = 0
#   c1_bare_reference (control)  use(Q)                                      -> 0 (today 0)
#   c2_named_reference (control) use(value := Q)                            -> 0 (today 0)
#   c3_group_declaration (control) use((int: x 7))                           -> 7 (today 7)
#   c4_group_declaration_named (control) use(value := (int: x 7))            -> 7 (today 7)
#   d1_bare_positional_no_field  a1 with a body that reads no field          -> 1, entered 1 (today 1 / 1): the call is admitted
#   d2_bare_named_no_field       a2 with a body that reads no field          -> 1, entered 1 (today 1 / 1)
#   d3_group_reference_no_field  a3 with a body that reads no field          -> 1, entered 1 (today 1 / 1)
#   e1_named_value_formal_no_read (control) id(v := int: x 8) for `int: v`, a body that reads no field -> a refusal (4), entered 0 (today 4 / 0: the rule of D-113)
import pathlib

OUT = pathlib.Path(__file__).resolve().parent
OUT.mkdir(exist_ok=True)

HEAD = (
    "Observed:\n"
    "    int: entered 0\n"
    "Seen:\n"
    "    int: value -1\n"
    "\n"
    "Q:\n"
    "    int: x 0\n"
    "\n"
)

MODEL_READ = "fn: use (@: value Q) int\n    return: value\\x\n\n"
MODEL_PLAIN = "fn: use (@: value Q) int\n    Observed\\entered := Observed\\entered + 1\n    return: 1\n\n"
VALUE_PLAIN = "fn: id (int: v) int\n    Observed\\entered := Observed\\entered + 1\n    return: 1\n\n"

FORMS = {
    "a1_bare_positional": (MODEL_READ, "use(int: x 7)"),
    "a2_bare_named": (MODEL_READ, "use(value := int: x 7)"),
    "a3_group_reference": (MODEL_READ, "use((Q))"),
    "c1_bare_reference": (MODEL_READ, "use(Q)"),
    "c2_named_reference": (MODEL_READ, "use(value := Q)"),
    "c3_group_declaration": (MODEL_READ, "use((int: x 7))"),
    "c4_group_declaration_named": (MODEL_READ, "use(value := (int: x 7))"),
    "d1_bare_positional_no_field": (MODEL_PLAIN, "use(int: x 7)"),
    "d2_bare_named_no_field": (MODEL_PLAIN, "use(value := int: x 7)"),
    "d3_group_reference_no_field": (MODEL_PLAIN, "use((Q))"),
    "e1_named_value_formal_no_read": (VALUE_PLAIN, "id(v := int: x 8)"),
}
for name, (records, call) in FORMS.items():
    (OUT / (name + ".lm2")).write_text(HEAD + records + "Wrap:\n    five:\n        Seen\\value := " + call + "\n", encoding="utf-8", newline="\n")
(OUT / "rows.tsv").write_text("".join(n + "\tWrap\\five\t-\tSeen\tvalue\n" for n in FORMS), encoding="utf-8", newline="\n")
print("probes:", len(FORMS))
