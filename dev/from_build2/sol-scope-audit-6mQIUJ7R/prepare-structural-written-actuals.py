"""Use one structural admission for written fields after selecting DATA and CODE."""

from pathlib import Path


job = Path(__file__).resolve().parent
path = Path("src/l2src/lmx_graph_run.lm2")
source = job / "tree-required-actual-writes" / path
out = job / "overlay-structural-written-actuals" / path
body = source.read_text(encoding="utf-8")

start = body.index("fn: lmx_graph_eval_structural (")
end = body.index("end: lmx_graph_eval_structural", start) + len("end: lmx_graph_eval_structural")
structural = body[start:end]
open_start = structural.index("    char@: result 0\n")
check_start = structural.index("    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4\n")
fields_start = structural.index("    c.LmxGraphReceivedData: received\n")
declarations = structural[open_start:check_start]
head = structural[:open_start] + structural[check_start:fields_start]
fields = structural[fields_start:].removesuffix("end: lmx_graph_eval_structural")
head += """    return: lmx_graph_eval_structural_fields(g, scope, code, data, expression, want_result, out)
end: lmx_graph_eval_structural"""
admission = """# Written actual fields have their own scope. Their receiving places are those
# of the already chosen DATA, and their CODE identity is fixed before a field runs.
fn: lmx_graph_eval_structural_fields (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: data; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out) int
"""
body = body[:start] + head + "\n\n" + admission + declarations + fields + "end: lmx_graph_eval_structural_fields" + body[end:]

start = body.index("fn: lmx_graph_call_explicit (")
end = body.index("# The same launch of a record without actuals", start)
explicit = body[start:end]
old = """    data := (cast: (c.Lmx@) chosen\\parent)
    c.LmxGraphReceivedData: received"""
new = """    data := (cast: (c.Lmx@) chosen\\parent)
    if: supplied != 0 && written != 0
        return: lmx_graph_eval_structural_fields(g, scope, chosen, data, (cast: (c.Lmx@) whole\\ref), want_result, out)
    ---
    c.LmxGraphReceivedData: received"""
if explicit.count(old) != 1:
    raise ValueError("Cannot locate DATA receipt of the selected explicit call")
explicit = explicit.replace(old, new)
body = body[:start] + explicit + body[end:]

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(body, encoding="utf-8", newline="\n")
