"""SOL-SONNET-DECL-EXPRESSION-NATIVE-20261203-07: compiled code takes a consumed declaration through the runtime.

Copies l2_graph_tool.lm2 of tree-receiving-updates-effects into work/ (beside this script), edits the copy and writes
decl.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_decl.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-declaration-native-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-receiving-updates-effects"
NAME = "src/l2src/l2_graph_tool.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
text = base
eol = "\r\n" if "\r\n" in text else "\n"


def real(s):
    return s.replace("~", chr(92)).replace("\n", eol)


def edit(old, new):
    global text
    found = text.count(real(old))
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(real(old), real(new))


HELPERS = """# A declaration written where a value is consumed: a declaring record (`int: x f()`, `int(k)`) or the named leaf of a
# literal declaration (`int: x 3`). The same record supplied as an actual is DATA and never reaches the numeric emitter. 1 or 0.
fn: lm_graph_written_declaration (c.LmxGraph@: g; @: raw) int
    int: kind (cast: (int) c.lmx_graph_kind(g, raw))
    if: (kind != 4 && kind != 10) || c.lmx_graph_name_of(g, raw) = 0
        return: 0
    if: kind = 10
        return: 1
    return: (cast: (int) (c.lmx_graph_declaration_place_name(g, raw) != 0))
end: lm_graph_written_declaration

# Its consumption as a number: the runtime executes the declaration where the code reaches it and gives its value, so the
# place, the admission, the effects and a missing value are the interpreter's. The emitter looks up no name and puts no
# number in place of an absent one.
fn: lm_graph_emit_declaration_number (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: holder; size_t: index; int@: temps; int@: temp) int
    c.LmxGraphEmitScratch: leave_storage
    char@: leave_failure (cast: (char@) leave_storage~failure)
    int: value temps[0]
    int: status 0
    lm_graph_emit_leave_text(leave_failure, temps[1], 1)
    temps[0] := value + 1
    c.fprintf(f, "        LmxWalkValue: l2_cv%d~n        lmx_walk_value_clear(@ l2_cv%d)~n        int: l2_t%d 0~n        if: lmx_graph_eval_record(l2_g, lmx_call_code, lmx_graph_get_in(l2_g, ", value, value, value)
    status := lm_graph_emit_address(g, f, scope, holder)
    c.fprintf(f, ", %zuU), @ l2_cv%d) != 0 || lmx_graph_result_int(l2_g, @ l2_cv%d, @ l2_t%d) != 0~n            %s~n", index, value, value, value, leave_failure)
    temp[0] := value
    return: status
end: lm_graph_emit_declaration_number

"""

marker = real("fn: lm_graph_emit_number (")
at = text.index(marker)
text = text[:at] + real(HELPERS) + text[at:]

# ---- 1. The numeric consumer: a declaration is executed by the runtime, before any branch reads its record ---------------
edit("""    if: c.lmx_graph_mixed_region(g, scope, raw, 0, @ grouped) = 0 && grouped != 0
        return: lm_graph_emit_evaluated(g, f, scope, (cast: (c.Lmx@) raw), temps, 1, temp)
    ---
""", """    if: c.lmx_graph_mixed_region(g, scope, raw, 0, @ grouped) = 0 && grouped != 0
        return: lm_graph_emit_evaluated(g, f, scope, (cast: (c.Lmx@) raw), temps, 1, temp)
    ---
    if: lm_graph_written_declaration(g, raw) != 0
        return: lm_graph_emit_declaration_number(g, f, scope, holder, index, temps, temp)
""")

# ---- 2. emit_operand also serves DATA positions: there a declaration record keeps today's answer and is not executed ----
edit("""            return: lm_graph_emit_application(g, f, scope, (cast: (c.Lmx@) raw), temps, decl_names, decl_slots, decl_n, 2, temp)
        status := lm_graph_emit_number(g, f, scope, holder, index, temps, decl_names, decl_slots, decl_n, @ number)
""", """            return: lm_graph_emit_application(g, f, scope, (cast: (c.Lmx@) raw), temps, decl_names, decl_slots, decl_n, 2, temp)
        if: lm_graph_written_declaration(g, raw) != 0
            status := lm_graph_emit_number_refused(f, temps, @ number)
        else:
            status := lm_graph_emit_number(g, f, scope, holder, index, temps, decl_names, decl_slots, decl_n, @ number)
        ---
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "decl.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
