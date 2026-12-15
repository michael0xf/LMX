import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-receiving-updates-effects"
tree = job / "tree-declaration-expression"
relative = "src/l2src/lmx_graph_run.lm2"
source = (base / relative).read_text(encoding="utf-8")


def replace_once(fragment, replacement):
    global source
    if source.count(fragment) != 1:
        raise ValueError(f"Expected one source fragment: {fragment[:80]}")
    source = source.replace(fragment, replacement)


record_entry = """# A value consumer keeps an application's authoritative result record. Its
"""
declaration_value = r"""# A reached declaration uses the existing writer at its physical occurrence.
# A numeric or record value consumer then reads the installed lexical place.
fn: lmx_graph_declaration_value (c.LmxGraph@: g; c.Lmx@: scope; @: raw; c.LmxWalkValue@: out; int@: matched) int
    @: inner void lmx_graph_ungroup(g, raw)
    c.Lmx@: declaration 0
    c.Lmx@: holder 0
    size_t: slot 0U
    int: status 0
    matched[0] := 0
    if: c.lmx_graph_record_class(g, inner) != c.LMX_TYPE_CTOR_DECLARATION
        return: 0
    matched[0] := 1
    declaration := (cast: (c.Lmx@) inner)
    holder := (cast: (c.Lmx@) declaration\parent)
    while: slot < c.lmx_graph_count(holder) && c.lmx_graph_get_in(g, holder, slot) != inner
        slot := slot + 1U
    if: slot >= c.lmx_graph_count(holder)
        return: 4
    status := lmx_graph_block_declaration_record(g, scope, holder, slot, inner, 0, 0)
    if: status != 0
        return: status
    return: lmx_graph_eval_record(g, scope, c.lmx_graph_get_in(g, declaration, 0U), out)
end: lmx_graph_declaration_value

"""
replace_once(record_entry, declaration_value + record_entry)
replace_once(
    """    if: g = 0 || out = 0
        return: 4
    if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
""",
    """    if: g = 0 || out = 0
        return: 4
    status := lmx_graph_declaration_value(g, scope, raw, out, @ grouped)
    if: status != 0 || grouped != 0
        return: status
    if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
""",
)
replace_once(
    """    c.LmxWalkValue: result
    int: grouped 0
    status := lmx_graph_mixed_region(g, scope, raw, @ result, @ grouped)
""",
    """    c.LmxWalkValue: result
    int: grouped 0
    status := lmx_graph_declaration_value(g, scope, raw, @ result, @ grouped)
    if: status != 0
        return: status
    if: grouped != 0
        return: lmx_graph_result_int(g, @ result, out)
    status := lmx_graph_mixed_region(g, scope, raw, @ result, @ grouped)
""",
)

shutil.copytree(base, tree)
module = tree / relative
module.write_text(source, encoding="utf-8", newline="\n")
manifest = tree / "inputs.sha256"
before = hashlib.sha256((base / relative).read_bytes()).hexdigest()
after = hashlib.sha256(module.read_bytes()).hexdigest()
original = manifest.read_text(encoding="utf-8")
previous = f"{before}  {relative}\n"
if original.count(previous) != 1:
    raise ValueError("Expected one matching input row")
manifest.write_text(original.replace(previous, f"{after}  {relative}\n"), encoding="utf-8", newline="\n")
