from pathlib import Path
import re
import subprocess


job = Path(__file__).resolve().parent
root = job.parents[1]
relative = "src/l2src/lmx_graph_run.lm2"
preview = job / "system-namespace-preview"
module = preview / relative
module.parent.mkdir(parents=True)
module.write_bytes((job / "selected-check-diagnostics/lmx_graph_run.lm2").read_bytes())
patch = (job.parent / "sol-sys-lexical-sonnet/sys-space.patch").read_text(encoding="utf-8")
patch = patch.replace("dev/pointer_forms/helper/s5/", "")
parts = re.split(r"(?m)(?=^@@ )", patch)
hunks = [part for part in parts[1:] if re.match(r"@@ -(5704|16176|16255),", part)]
assert len(hunks) == 3
prepared = preview / "namespace.patch"
prepared.write_text(parts[0] + "".join(hunks), encoding="utf-8", newline="\n")
subprocess.run(
    ["git", "apply", f"--directory={preview.relative_to(root).as_posix()}", str(prepared)],
    cwd=root,
    check=True,
)
source = module.read_text(encoding="utf-8")


def edit(old, new):
    global source
    assert source.count(old) == 1, old[:100]
    source = source.replace(old, new)


edit(
    "status := lmx_graph_compile_from(g, target, data, body, 0, 0)",
    "status := lmx_graph_compile_from(g, target, data, body, 0, 0, 0)",
)
edit(
    "if: methods != 0 && c.lmx_graph_method(g, callee) != 0\n",
    "if: methods != 0 && c.lmx_graph_method(g, callee) != 0 && lmx_graph_system_method(g, callee) = 0\n",
)
edit(r"""# What the system level of the live traversal answers to name, or 0.
fn: lmx_graph_system_binding (c.LmxGraph@: g; char@: name; @@: declared) @
    c.LmxGraphSpace@: space c.lmx_graph_space(g)
    c.Lmx@: level 0
    @: value void 0
    if: space = 0 || name = 0
        return: 0
    level := (cast: (c.Lmx@) c.lmx_graph_space_find(g, (cast: (c.Lmx@) space\root), c.lmx_graph_intern("()system", 8U)))
""", r"""fn: lmx_graph_system_level (c.LmxGraph@: g) c.Lmx@
    c.LmxGraphSpace@: space c.lmx_graph_space(g)
    if: space = 0
        return: 0
    return: (cast: (c.Lmx@) c.lmx_graph_space_find(g, (cast: (c.Lmx@) space\root), c.lmx_graph_intern("()system", 8U)))
end: lmx_graph_system_level

# A method declared in the system level uses the kernel entry in each image.
# Previously compiled user definitions still participate in explicit compilation.
fn: lmx_graph_system_method (c.LmxGraph@: g; c.Lmx@: method) int
    c.Lmx@: level lmx_graph_system_level(g)
    c.Lmx@: declaration (cast: (c.Lmx@) method\parent)
    if: level = 0 || declaration = 0
        return: 0
    c.Lmx@: owner (cast: (c.Lmx@) declaration\parent)
    if: owner = 0
        return: 0
    return: (cast: (int) (owner\parent = level))
end: lmx_graph_system_method

# What the system level of the live traversal answers to name, or 0.
fn: lmx_graph_system_binding (c.LmxGraph@: g; char@: name; @@: declared) @
    c.Lmx@: level lmx_graph_system_level(g)
    @: value void 0
""")
module.write_text(source, encoding="utf-8", newline="\n")
