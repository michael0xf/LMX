#!/usr/bin/env python3
# mac, 23 December 2026, fable_pc's rule: one thunk for each machine shape of a signature; every pointer TYPE (of a function
# too) is one class and passes as `void *`, every other TYPE stays under its own C name. A row holds the entry and the number
# of its shape. Inputs and scratch as classes.py.
#   python3 -B dev/k3-work/mac/native-measure/shapes.py <active.json> <the C without the table>
import json, os, pathlib, re, subprocess, sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text())
text = pathlib.Path(sys.argv[2]).read_text(errors="replace")
fnptr = set(re.findall(r"typedef[^;{}]*\(\s*\*\s*([A-Za-z_]\w*)\s*\)\s*\(", text))

def klass(t):
    t = t.strip()
    if "(" in t or "*" in t or t in fnptr:
        return "void *"
    return " ".join(w for w in t.split() if w not in ("const", "volatile"))

shapes, of_sig = {}, {}
for s in data["signatures"]:
    key = (klass(s["ret"]), tuple(klass(p) for p in s["params"]))
    of_sig[s["index"]] = shapes.setdefault(key, len(shapes))
rows = data["rows"]
print(f"rows {len(rows)}; signatures by TYPE {len(data['signatures'])}; machine shapes {len(shapes)}")

thunks = []
for (ret, params), n in shapes.items():
    kinds = ", ".join(params) or "void"
    args = ", ".join(f"*({p} *)actuals[{i}]" for i, p in enumerate(params))
    call = f"(({ret} (*)({kinds}))entry)({args})"
    body = f"    {call};\n" if ret == "void" else f"    *({ret} *)result = {call};\n"
    thunks.append(f"static int lmx_s{n}(void ** actuals, void * result, void * failure, void * entry) {{\n{body}    return 0;\n}}")
table = ["typedef struct { void * entry; unsigned int shape; } lmx_row;",
         f"static const lmx_row lmx_rows[{len(rows)}] = {{"]
table += [f"    {{ (void *){r['name']}, {of_sig[r['sig']]}U }}," for r in rows]
table += ["};", f"typedef int (*lmx_thunk)(void **, void *, void *, void *);",
          f"static const lmx_thunk lmx_shapes[{len(shapes)}] = {{ " + ", ".join(f"lmx_s{n}" for n in shapes.values()) + " };",
          "void * lmx_rows_keep(void) { return (void *)lmx_rows; }", "void * lmx_shapes_keep(void) { return (void *)lmx_shapes; }"]

work = pathlib.Path("build/mac/native")
work.mkdir(parents=True, exist_ok=True)
tcc = os.path.expanduser("~/.local/opt/lmx-tcc-mac/bin/tcc")
flags = ["-pthread", "-D_GNU_SOURCE", "-include", "dev/k3-work/mac/mac_shim.h"]

def size(name, block):
    c = work / f"{name}.c"
    c.write_text(text + "\n" + "\n".join(block) + "\n")
    subprocess.run([tcc, *flags, "-o", str(work / name), str(c)], check=True)
    return os.path.getsize(work / name)

base = size("without", [])
got = size("shaped", thunks + table)
print(f"without: {base} bytes; with rows and shape thunks: {got} bytes, +{got - base} ({100 * (got - base) / base:.1f} %)")
