import hashlib
from pathlib import Path
import shutil
import subprocess


job = Path(__file__).resolve().parent
base = job / "tree-typed-expression-release-draft"
tree = job / "tree-dense-array-literals-v2"
relative = "src/l2src/l2_graph_tool.lm2"
patch = job.parent / "sol-dense-literal-sonnet/dense.patch"
before = (base / relative).read_bytes()
shutil.copytree(base, tree)
prefix = tree.relative_to(job.parents[1]).as_posix()
subprocess.run(["git", "apply", f"--directory={prefix}", str(patch)], cwd=job.parents[1], check=True)

module = tree / relative
source = module.read_text(encoding="utf-8")
start = source.index("# The numbers a described dense Array holds")
end = source.index("# One temporary source-address map", start)
source = source[:start] + r"""# Restore a dense scalar Array with the same literal codec as a scalar leaf.
fn: lm_graph_emit_dense_numbers (c.LmxGraph@: g; c.FILE@: f; c.LmxArray@: dense; c.Lmx@: description; size_t: count; size_t: id) int
    c.LmxGraphEmitScratch: name_storage
    char@: spelled (cast: (char@) name_storage\returned)
    @: element 0
    char@: source_word 0
    size_t: j 0U
    if: count = 0U || c.lmx_graph_leaf_kind(description) != 1 || c.lmx_graph_leaf_absent(description) != 0
        return: 0
    c.fprintf(f, "        LmxScalarLiteral: l2_elit%zu\n        @: LmxScalarLiteral l2_elitp%zu @ l2_elit%zu\n        int: l2_estatus%zu 0\n", id, id, id, id)
    while: j < count
        element := c.lmx_array_cell_in((cast: (c.LmxArena@) g\arena), dense, j)
        if: c.lmx_graph_scalar_typed_text(g, element, @ source_word, spelled, 64U) != 0
            return: 1
        c.fputs("        if: lmx_graph_literal_read(", f)
        lm_graph_emit_quoted(f, spelled)
        c.fprintf(f, ", %zuU, @ l2_elit%zu) != 0\n            return: 1\n", (cast: (size_t) c.strlen(spelled)), id)
        c.fprintf(f, "        l2_estatus%zu: lmx_graph_leaf_store_literal(l2_g, lmx_array_cell_in(arena, l2_arr%zu, %zuU), @ l2_elit%zu)\n", id, id, j, id)
        c.fprintf(f, "        c.free((cast: (@: void) l2_elitp%zu\\text))\n", id)
        c.fprintf(f, "        if: l2_estatus%zu != 0\n            return: 1\n", id)
        j := j + 1U
    ---
    return: 0
end: lm_graph_emit_dense_numbers

""" + source[end:]
old = "status := lm_graph_emit_dense_numbers(g, f, dense, dense_payload\\size, id)"
new = "status := lm_graph_emit_dense_numbers(g, f, dense, c.lmx_types_array_element(type_ref), dense_payload\\size, id)"
assert source.count(old) == 1
source = source.replace(old, new)
module.write_text(source, encoding="utf-8", newline="\n")

manifest = (base / "inputs.sha256").read_bytes()
old_entry = f"{hashlib.sha256(before).hexdigest()}  {relative}\n".encode()
new_entry = f"{hashlib.sha256(module.read_bytes()).hexdigest()}  {relative}\n".encode()
assert manifest.count(old_entry) == 1
(tree / "inputs.sha256").write_bytes(manifest.replace(old_entry, new_entry))
