# coder, 5 Dec 2026. Scratch (build2): the probe pair of D-114's second patch (lmx_graph_slot_materialize composes a DATA record
# whose written value is the copy receiver's call). The wide-row form: a wrapper record, the entry Wrap\five, places at the sentinel.
# Expectations by the rule (docs/spec/L1_spec_en.md#copy-merge), written before any run:
#   a1_copy_colon / a2_copy_at      Copied: copy: Orig / Copied: copy(@Orig); Copied\read()               -> 7 (today 3)
#   c1_original_data                Orig\value := 77, then Copied\read()                                  -> 77 (today: 3 or -1)
#   c2_no_actual_refuses            the copy of a record with a required input, called without the actual      -> a refusal (5), entered 0
#   b1_plain_literal (control)      a DATA record with a literal, read through the path                      -> 9 (today 9)
#   b2_call_deferred_path (control) a root record whose value is an ordinary call, read through a path step    -> today's answer, unchanged by the patch
#   b3_call_bare_name (control)     the same record read by its bare name                                 -> today's answer, unchanged by the patch
#   b4_merge_head (control)         Merged: merge(@Orig @Other) -- not wired by this patch: today's answer must not change
#   python -I -B gen_d114.py
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "d114"
OUT.mkdir(exist_ok=True)

HEAD = (
    "Observed:\n"
    "    int: entered 0\n"
    "Seen:\n"
    "    int: value -1\n"
    "\n"
    "Orig:\n"
    "    int: value 1\n"
    "    read:\n"
    "        return: value\n"
    "\n"
    "Req:\n"
    "    int: value 9\n"
    "    required: value\n"
    "    read:\n"
    "        Observed\\entered := Observed\\entered + 1\n"
    "        return: value\n"
    "\n"
    "Other:\n"
    "    int: extra 5\n"
    "\n"
)


def prog(records: str, body: str) -> str:
    return HEAD + records + "Wrap:\n    five:\n" + "".join("        " + l.strip() + "\n" for l in body.split("\n") if l.strip())


FORMS = {
    "a1_copy_colon": ("Copied:\n    copy: Orig\n\n", "Seen\\value := Copied\\read()"),
    "a2_copy_at": ("Copied:\n    copy(@Orig)\n\n", "Seen\\value := Copied\\read()"),
    "c1_original_data": ("Copied:\n    copy: Orig\n\n", "Orig\\value := 77\nSeen\\value := Copied\\read()"),
    "c2_no_actual_refuses": ("CopyReq:\n    copy: Req\n\n", "Seen\\value := CopyReq\\read()"),
    "b1_plain_literal": ("Plain:\n    int: v 9\n\n", "Seen\\value := Plain\\v"),
    "b2_call_deferred_path": (
        "fn: make () int\n    Observed\\entered := Observed\\entered + 1\n    return: 7\n\nBox:\n    Late: make()\n\n",
        "Seen\\value := Box\\Late",
    ),
    "b3_call_bare_name": (
        "fn: make () int\n    Observed\\entered := Observed\\entered + 1\n    return: 7\n\nLateB: make()\n\n",
        "Seen\\value := LateB",
    ),
    "b4_merge_head": ("Merged:\n    merge(@Orig @Other)\n\n", "Seen\\value := Merged\\read()"),
}
rows = []
for name, (records, body) in FORMS.items():
    (OUT / (name + ".lm2")).write_text(prog(records, body), encoding="utf-8", newline="\n")
    rows.append(name + "\tWrap\\five\t-\tSeen\tvalue")
(OUT / "rows.tsv").write_text("".join(r + "\n" for r in rows), encoding="utf-8", newline="\n")
print("probes:", len(FORMS))
