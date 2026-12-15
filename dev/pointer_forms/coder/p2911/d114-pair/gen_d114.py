# coder, 5 Dec 2026. The probe pair of D-114 (a record DEFINED by a composition receiver's call -- `Copied: copy(@Orig)`,
# `Merged: merge(@Orig @Other)` -- is the composed record; steps/defects.md, D-114). The wide-row form: a wrapper record, the
# entry Wrap\five, places at the sentinel. Regenerates the probes beside this file:
#   python -I -B gen_d114.py            (cwd = anywhere)
# Expectations by the rule (docs/spec/L1_spec_en.md#copy-merge), written before any run. Third edition; what the two first
# ones got wrong is recorded in steps/defects.md (D-114):
#  - the records whose methods are called as values declare `return: int` in their DATA (a launch without a described
#    result answers 5);
#  - a whole source is passed as `@Source` -- `copy(@A)`, `merge(@A @B)`; a bare name is an lmx-link and the ordinary
#    actual-argument stream expands it into its fields ("the ordinary actual-argument stream still expands lmx-links"; the
#    author's `@: R merge(A; B)` tests give R the fields x and y). `copy: Orig` with a bare name is no whole copy: the
#    link's first field is the int place `value`, not a Structure source -- a refusal (4).
# Today's answers are those of linux-s5-27 (the kernel before fix #3).
#   a1_copy_colon (the link rule)             Copied: copy: Orig; Copied\read()                     -> 4: a bare name is a link; its first field is no Structure source (today 3: the path failure)
#   a2_copy_at                                Copied: copy(@Orig); Copied\read()                     -> 1 (today 3): the copied method reads its original DATA
#   a3_copy_at_with_actual                    CopyReq: copy(@Req); CopyReq\read(value := 43)         -> 43, entered 1 (today 3): the package's explicit_copy in the rule's spelling
#   c1_original_data                          Orig\value := 77, then Copied\read()                   -> 77 (today 3): copy shares the slots
#   c2_no_actual_refuses                      the copy of a record with a required input, no actual  -> a refusal (5), entered 0 (today 3)
#   b4_merge_head                             Merged: merge(@Orig @Other); Merged\read()             -> 1 (today 3): the method reads its MAPPED copy
#   m2_merge_is_deep_copy                     the opening, then Orig\value := 77, then Merged\read()   -> 101 (today 3): the original's later write is not seen
#   m3_merge_takes_opening_state              Orig\value := 77 BEFORE the opening, then Merged\read() -> 77 (today 3): the copy is taken at the opening
#   m4_merge_later_source_overlays            merge(@Orig @Later) with Later\value 9; Merged\read()  -> 9 (today 3): a later matching field replaces the value
#   b1_plain_literal (control)                a DATA record with a literal, read through the path     -> 9 (today 9)
#   b2_call_deferred_path (control)           a root record whose value is an ordinary call, a path -> 11 (today 11), unchanged
#   b3_call_bare_name (control)               the same record read by its bare name                -> 11 (today 11), unchanged
#   m5_method_single_copy                     a record whose only field is a composition call, CALLED (`Box\make()`) -> 5 (today 5): such a record is data defined by the composition; a call of a data record answers as m6
#   m6_call_of_data_record (control)          the call of a plain data record (`Box\make()`)         -> 5 (today 5)
#   m7_copy_read_twice                        `Copied\read() + Copied\read()`                        -> 2 (today 3): composed once, read twice
import pathlib

OUT = pathlib.Path(__file__).resolve().parent
OUT.mkdir(exist_ok=True)

HEAD = (
    "Observed:\n"
    "    int: entered 0\n"
    "Seen:\n"
    "    int: value -1\n"
    "    int: tmp 0\n"
    "\n"
    "Orig:\n"
    "    int: value 1\n"
    "    return: int\n"
    "    read:\n"
    "        return: value\n"
    "\n"
    "Later:\n"
    "    int: value 9\n"
    "\n"
    "Req:\n"
    "    int: value 9\n"
    "    required: value\n"
    "    return: int\n"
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
    "a3_copy_at_with_actual": ("CopyReq:\n    copy(@Req)\n\n", "Seen\\value := CopyReq\\read(value := 43)"),
    "c1_original_data": ("Copied:\n    copy(@Orig)\n\n", "Orig\\value := 77\nSeen\\value := Copied\\read()"),
    "c2_no_actual_refuses": ("CopyReq:\n    copy(@Req)\n\n", "Seen\\value := CopyReq\\read()"),
    "b4_merge_head": (MERGED, "Seen\\value := Merged\\read()"),
    "m2_merge_is_deep_copy": (MERGED, "Seen\\tmp := Merged\\read()\nOrig\\value := 77\nSeen\\value := Merged\\read() + Seen\\tmp * 100"),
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
    "m5_method_single_copy": ("Box:\n    make:\n        copy: @Orig\n\n", "Seen\\value := Box\\make()"),
    "m6_call_of_data_record": (
        "Box:\n    make:\n        int: value 1\n        read:\n            return: value\n\n",
        "Seen\\value := Box\\make()",
    ),
    "m7_copy_read_twice": ("Copied:\n    copy(@Orig)\n\n", "Seen\\value := Copied\\read() + Copied\\read()"),
}
for name, (records, body) in FORMS.items():
    (OUT / (name + ".lm2")).write_text(prog(records, body), encoding="utf-8", newline="\n")
(OUT / "rows.tsv").write_text("".join(n + "\tWrap\\five\t-\tSeen\tvalue\n" for n in FORMS), encoding="utf-8", newline="\n")
print("probes:", len(FORMS))
