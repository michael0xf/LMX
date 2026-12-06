# coder, 5 Dec 2026. The probe pair of D-114's kernel changes (lmx_graph_slot_materialize composes a DATA record whose written
# value is a composition receiver's call: the copy head, then the merge head). The wide-row form: a wrapper record, the entry
# Wrap\five, places at the sentinel. Regenerates the probes beside this file:
#   python -I -B gen_d114.py            (cwd = anywhere)
# Expectations by the rule (docs/spec/L1_spec_en.md#copy-merge), written before any run:
#   a1_copy_colon / a2_copy_at      Copied: copy: Orig / Copied: copy(@Orig); Copied\read()               -> 7 (today 3)
#   c1_original_data                Orig\value := 77, then Copied\read()                                  -> 77 (today 3): copy shares the slots
#   c2_no_actual_refuses            the copy of a record with a required input, called without the actual      -> a refusal (5), entered 0 (today 3)
#   b4_merge_head = m1              Merged: merge(@Orig @Other); Merged\read()                            -> 1 (today 3): the method reads its MAPPED copy
#   m2_merge_is_deep_copy           the opening, then Orig\value := 77, then Merged\read() again             -> 101 (today 3): the original's later write is not seen
#   m3_merge_takes_opening_state    Orig\value := 77 BEFORE the opening, then Merged\read()                 -> 77 (today 3): the copy is taken at the opening
#   m4_merge_later_source_overlays  merge(@Orig @Later) with Later\value 9; Merged\read()                   -> 9 (today 3): a later matching field replaces the value
#   b1_plain_literal (control)      a DATA record with a literal, read through the path                      -> 9 (today 9)
#   b2_call_deferred_path (control) a root record whose value is an ordinary call, read through a path step    -> today's answer (11), unchanged
#   b3_call_bare_name (control)     the same record read by its bare name                                 -> today's answer (11), unchanged
#   m5_method_single_copy           a record whose only field is a composition call, CALLED (`Box\make()`)    -> 5 (today 5): by the rule such a record is data defined by the composition, and a call of a data record answers as m6
#   m6_call_of_data_record (control) the call of a plain data record (`Box\make()`)                           -> 5 (today 5)
#   m7_copy_read_twice              `Copied\read() + Copied\read()`                                        -> 2 (today 3): composed once, read twice
import pathlib

OUT = pathlib.Path(__file__).resolve().parent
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
    "Later:\n"
    "    int: value 9\n"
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


MERGED = "Merged:\n    merge(@Orig @Other)\n\n"
FORMS = {
    "a1_copy_colon": ("Copied:\n    copy: Orig\n\n", "Seen\\value := Copied\\read()"),
    "a2_copy_at": ("Copied:\n    copy(@Orig)\n\n", "Seen\\value := Copied\\read()"),
    "c1_original_data": ("Copied:\n    copy: Orig\n\n", "Orig\\value := 77\nSeen\\value := Copied\\read()"),
    "c2_no_actual_refuses": ("CopyReq:\n    copy: Req\n\n", "Seen\\value := CopyReq\\read()"),
    "b4_merge_head": (MERGED, "Seen\\value := Merged\\read()"),
    "m2_merge_is_deep_copy": (MERGED, "int: first Merged\\read()\nOrig\\value := 77\nSeen\\value := Merged\\read() + first * 100"),
    "m3_merge_takes_opening_state": (MERGED, "Orig\\value := 77\nSeen\\value := Merged\\read()"),
    "m4_merge_later_source_overlays": ("Merged:\n    merge(@Orig @Later)\n\n", "Seen\\value := Merged\\read()"),
    "b1_plain_literal": ("Plain:\n    int: v 9\n\n", "Seen\\value := Plain\\v"),
    "b2_call_deferred_path": (
        "fn: make () int\n    Observed\\entered := Observed\\entered + 1\n    return: 7\n\nBox:\n    Late: make()\n\n",
        "Seen\\value := Box\\Late",
    ),
    "b3_call_bare_name": (
        "fn: make () int\n    Observed\\entered := Observed\\entered + 1\n    return: 7\n\nLateB: make()\n\n",
        "Seen\\value := LateB",
    ),
    "m5_method_single_copy": ("Box:\n    make:\n        copy: Orig\n\n", "Seen\\value := Box\\make()"),
    "m6_call_of_data_record": (
        "Box:\n    make:\n        int: value 1\n        read:\n            return: value\n\n",
        "Seen\\value := Box\\make()",
    ),
    "m7_copy_read_twice": ("Copied:\n    copy: Orig\n\n", "Seen\\value := Copied\\read() + Copied\\read()"),
}
for name, (records, body) in FORMS.items():
    (OUT / (name + ".lm2")).write_text(prog(records, body), encoding="utf-8", newline="\n")
(OUT / "rows.tsv").write_text("".join(n + "\tWrap\\five\t-\tSeen\tvalue\n" for n in FORMS), encoding="utf-8", newline="\n")
print("probes:", len(FORMS))
