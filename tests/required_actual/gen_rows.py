# gen_rows.py -- the runner rows of tests/required_actual (plan item 4; K37 item 4).
# The wide-row route: one wrapped unit per observation, rows.tsv with the entry column.
# The .lm2 per row = the unit (the single source) + the wrapper (Seen/Wrap for the int
# cases, SeenPtr/Wrap for explicit_null); the entry body has no return: the launch of a
# body without a result refuses 5 on `return:` (K37 item 2), the wrapper assigns the
# structural call's result into a place.
# The .expected per row = the canonical dump form of the graph AFTER the observation,
# written from the rule before any run: the FORM is the print of required_actual.lm2 on
# linux-s5-23 (graph binary 01cf066a..., opus-linux-s5-23-graph02) -- the printer's
# rendering of the unit, named so the template has provenance when the printer changes;
# the VALUES (Observed\entered, Seen\value, SeenPtr\pointer) are the pending expectation's,
# substituted mechanically. No dump of a run is copied.
#   python -I -B gen_rows.py            (cwd = the LMX root)
# Regeneration note: TEMPLATE is the canonical rendering of required_actual.lm2; when the
# unit changes, the template's changed records are updated with it (the values stay the
# slots {ENTERED}).
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PENDING = ROOT / "tests" / "required_actual" / "expectations.pending.json"
UNIT = ROOT / "tests" / "required_actual" / "required_actual.lm2"
OUT = ROOT / "tests" / "required_actual" / "rows"
OUT.mkdir(exist_ok=True)

TEMPLATE = '    Observed:\n        int: entered {ENTERED}\n    end: Observed\n    RequiredData:\n        int: value 9\n        required: value\n        return: int\n        read:\n            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n            return: value\n        end: read\n    end: RequiredData\n    RequiredInline:\n        required:\n            int: value 9\n        end: required\n        return: int\n        read:\n            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n            return: value\n        end: read\n    end: RequiredInline\n    RequiredCode:\n        int: value 9\n        return: int\n        read:\n            required: value\n            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n            return: value\n        end: read\n        retained:\n            int: first RequiredCode\\read((:= value 17))\n            return: RequiredCode\\read()\n        end: retained\n    end: RequiredCode\n    CopiedMethods: (copy (@ RequiredCode))\n    RequiredRecursive:\n        int: value\n        return: int\n        missing:\n            required: value\n            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n            if: (value > 0) ((return RequiredRecursive\\missing()))\n            return: value\n        end: missing\n        supplied:\n            required: value\n            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n            if: (value > 0) ((return RequiredRecursive\\supplied((:= value (value - 1)))))\n            return: value\n        end: supplied\n    end: RequiredRecursive\n    RequiredPointer:\n        @: pointer\n        return: @\n        read:\n            required: pointer\n            return: pointer\n        end: read\n    end: RequiredPointer\n    OrdinaryLexical:\n        int: value\n        return: int\n        read:\n            return: value\n        end: read\n        retained:\n            int: first OrdinaryLexical\\read((:= value 17))\n            return: OrdinaryLexical\\read()\n        end: retained\n    end: OrdinaryLexical\n    RequiredCases:\n        return: int\n        explicit_positional:\n            return: RequiredData\\read(7)\n        end: explicit_positional\n        explicit_named:\n            return: RequiredData\\read((:= value 8))\n        end: explicit_named\n        explicit_expression:\n            int: source 20\n            return: RequiredCode\\read((:= value (source + 22)))\n        end: explicit_expression\n        explicit_copy:\n            return: CopiedMethods\\read((:= value 43))\n        end: explicit_copy\n        inline_override:\n            return: RequiredInline\\read((:= value 44))\n        end: inline_override\n        data_default_missing:\n            return: RequiredData\\read()\n        end: data_default_missing\n        inline_default_missing:\n            return: RequiredInline\\read()\n        end: inline_default_missing\n        code_default_missing:\n            return: RequiredCode\\read()\n        end: code_default_missing\n        caller_visible_missing:\n            int: value 21\n            return: RequiredCode\\read()\n        end: caller_visible_missing\n        retained_missing:\n            return: RequiredCode\\retained()\n        end: retained_missing\n        recursive_missing:\n            return: RequiredRecursive\\missing((:= value 1))\n        end: recursive_missing\n        recursive_supplied:\n            return: RequiredRecursive\\supplied((:= value 3))\n        end: recursive_supplied\n        ordinary_lexical_retained:\n            return: OrdinaryLexical\\retained()\n        end: ordinary_lexical_retained\n        explicit_absent_read:\n            int: missing\n            return: RequiredCode\\read((:= value missing))\n        end: explicit_absent_read\n        explicit_wrong_type:\n            return: RequiredData\\read((:= value ((int member 1))))\n        end: explicit_wrong_type\n    end: RequiredCases\n    RequiredPointerCases:\n        return: @\n        explicit_null:\n            return: RequiredPointer\\read((:= pointer 0))\n        end: explicit_null\n    end: RequiredPointerCases'

pending = json.loads(PENDING.read_text(encoding="utf-8"))
unit_text = UNIT.read_text(encoding="utf-8")
assert unit_text.rstrip("\n")  # the single source must exist

PINS = {
    "return": "0 1 0",
    "required_refusal": "1 1 5",
    "ordinary_absence_refusal": "1 1 5",
    "ordinary_type_refusal": "1 1 4",
}

rows = []
# D-114 (L1 copy-merge: copy transfers the addresses held in the source's slots; a copied method keeps its original
# parent/DATA): after explicit_copy the AFTER dump holds the COMPOSED record -- the slots of the source, shared -- in
# place of the call. Written from the rule before any run; the rendering is the printer's record form, as RequiredCode's.
COMPOSED = (
    "    CopiedMethods:\n"
    "        int: value 9\n"
    "        return: int\n"
    "        read:\n"
    "            required: value\n"
    "            :=: (Observed \\ entered) ((Observed \\ entered) + 1)\n"
    "            return: value\n"
    "        end: read\n"
    "        retained:\n"
    "            int: first RequiredCode\\read((:= value 17))\n"
    "            return: RequiredCode\\read()\n"
    "        end: retained\n"
    "    end: CopiedMethods"
)
for case in pending["cases"]:
    cid = case["id"]
    entry = case["entry"]
    exp = case["expected"]
    outcome = exp["outcome"]
    entered = exp.get("Observed\\entered", 0)
    body = TEMPLATE.replace("{ENTERED}", str(entered))
    if cid == "explicit_copy":
        body = body.replace("    CopiedMethods: (copy (@ RequiredCode))", COMPOSED)
    place = "SeenPtr" if cid == "explicit_null" else "Seen"
    if cid == "explicit_null":
        # explicit_null keeps 0: there is no non-null pointer literal to sentinel against;
        # the row is judged by its pin (0 1 0) and the AFTER dump, not by the place alone.
        src_wrapper = (
            "SeenPtr:" + chr(10) +
            "    @: pointer 0" + chr(10) +
            chr(10) +
            "Wrap:" + chr(10) +
            "    five:" + chr(10) +
            "        SeenPtr\\pointer := " + entry + "()" + chr(10)
        )
        exp_wrapper = (
            "SeenPtr:" + chr(10) +
            "    @: pointer 0" + chr(10) +
            "end: SeenPtr" + chr(10) +
            "Wrap: (five (:= (SeenPtr \\ pointer) " + entry + "()))" + chr(10)
        )
    else:
        # The wrapper's place starts at the sentinel -1 (no case returns it): the row can
        # tell "assigned" from "not assigned". The .expected carries the rule's value -- the
        # pending's return when the case returns; the sentinel -1 stays when it refuses
        # (the assignment never ran).
        value = exp.get("return", -1)
        src_wrapper = (
            "Seen:" + chr(10) +
            "    int: value -1" + chr(10) +
            chr(10) +
            "Wrap:" + chr(10) +
            "    five:" + chr(10) +
            "        Seen\\value := " + entry + "()" + chr(10)
        )
        exp_wrapper = (
            "Seen:" + chr(10) +
            "    int: value " + str(value) + chr(10) +
            "end: Seen" + chr(10) +
            "Wrap: (five (:= (Seen \\ value) " + entry + "()))" + chr(10)
        )
    (OUT / (cid + ".lm2")).write_text(unit_text + chr(10) + src_wrapper, encoding="utf-8", newline="\n")
    expected = (
        "L2:" + chr(10) +
        body + chr(10) +
        chr(10).join("    " + ln for ln in exp_wrapper.split(chr(10)) if ln.strip()) + chr(10) +
        "end: L2" + chr(10)
    )
    (OUT / (cid + ".expected")).write_text(expected.rstrip(chr(10)) + chr(10), encoding="utf-8", newline="\n")
    rows.append((cid, "graph", "tests/required_actual/rows/" + cid + ".lm2", PINS[outcome], "Wrap\\five"))

(OUT / "rows.tsv").write_text(
    "name\tkind\tsource\tpin\tentry" + "\n" +
    "".join("\t".join(r) + "\n" for r in rows), encoding="utf-8", newline="\n")
print("rows:", len(rows))
