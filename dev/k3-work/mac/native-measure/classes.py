#!/usr/bin/env python3
# mac, 23 December 2026, for opus and fable_pc: how many thunks and how many bytes if a thunk is held by the C CLASS of each
# input and of the result, not by its TYPE; and what a row costs without and with fifth's chain array. Reads the JSON and the C
# that mac-haiku's run_measure.py left (build/mac-haiku/measure/mac-tool/), writes scratch C under build/mac/native/.
#   python3 -B dev/k3-work/mac/native-measure/classes.py <active.json> <the C without the table>
# Classes: every object pointer one; every function pointer one; integers by width and sign (LP64: the Mac); float; double;
# long double; a record by value by its own TYPE; no result. A thunk calls its entry through a pointer cast to the classes.
import json, os, pathlib, re, subprocess, sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text())
source = pathlib.Path(sys.argv[2])
text = source.read_text(errors="replace")
fnptr = set(re.findall(r"typedef[^;{}]*\(\s*\*\s*([A-Za-z_]\w*)\s*\)\s*\(", text))
WIDTH = {"char": "i8", "signed char": "i8", "unsigned char": "u8", "_Bool": "u8", "short": "i16", "unsigned short": "u16",
         "int": "i32", "unsigned int": "u32", "unsigned": "u32", "uint32_t": "u32", "int32_t": "i32", "long": "i64",
         "long long": "i64", "ptrdiff_t": "i64", "intptr_t": "i64", "unsigned long": "u64", "unsigned long long": "u64",
         "size_t": "u64", "uint64_t": "u64", "uintptr_t": "u64", "int64_t": "i64", "uint16_t": "u16", "uint8_t": "u8"}
C_OF = {"i8": "signed char", "u8": "unsigned char", "i16": "short", "u16": "unsigned short", "i32": "int", "u32": "unsigned int",
        "i64": "long long", "u64": "unsigned long long", "ptr": "void *", "fn": "lmx_fn", "float": "float", "double": "double",
        "long double": "long double", "void": "void"}

def klass(t):
    t = t.strip()
    if "(" in t or t in fnptr:
        return "fn"
    if "*" in t:
        return "ptr"
    t = " ".join(w for w in t.split() if w not in ("const", "volatile"))
    if t in WIDTH:
        return WIDTH[t]
    if t in ("float", "double", "long double", "void"):
        return t
    return "record " + t

def ctype(k):
    return k[7:] if k.startswith("record ") else C_OF[k]

classes, of_sig = {}, {}
for s in data["signatures"]:
    key = (klass(s["ret"]), tuple(klass(p) for p in s["params"]))
    of_sig[s["index"]] = classes.setdefault(key, len(classes))
rows = data["rows"]
print(f"rows {len(rows)}; signatures by TYPE {len(data['signatures'])}; by C class {len(classes)}")
records = sorted({k for r, ps in classes for k in (r, *ps) if k.startswith("record ")})
print("records by value:", [k[7:] for k in records] or "none")

def thunks():
    out = ["typedef void (*lmx_fn)(void);"]
    for (ret, params), n in classes.items():
        kinds = ", ".join(ctype(p) for p in params) or "void"
        args = ", ".join(f"*({ctype(p)} *)actuals[{i}]" for i, p in enumerate(params))
        call = f"(({ctype(ret)} (*)({kinds}))entry)({args})"
        body = f"    {call};\n" if ret == "void" else f"    *({ctype(ret)} *)result = {call};\n"
        out.append(f"static int lmx_c{n}(void ** actuals, void * result, void * failure, void * entry) {{\n{body}    return 0;\n}}")
    return out

def table(depth):
    out = []
    if depth:
        for i in range(len(rows)):
            out.append(f"static const size_t lmx_chain{i}[{depth}] = {{ {', '.join(['1U'] * depth)} }};")
        out.append("typedef struct { const size_t * chain; size_t depth; void * entry; void * thunk; } lmx_row;")
    else:
        out.append("typedef struct { void * entry; void * thunk; } lmx_row;")
    out.append(f"static const lmx_row lmx_rows[{len(rows)}] = {{")
    for i, r in enumerate(rows):
        head = f"lmx_chain{i}, {depth}U, " if depth else ""
        out.append(f"    {{ {head}(void *){r['name']}, (void *)lmx_c{of_sig[r['sig']]} }},")
    out.append("};")
    out.append("void * lmx_rows_keep(void) { return (void *)lmx_rows; }")
    return out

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
print(f"without the table: {base} bytes")
for label, depth in (("rows {entry, thunk}", 0), ("rows with a chain of 3", 3), ("rows with a chain of 5", 5)):
    got = size(f"d{depth}", thunks() + table(depth))
    print(f"{label}: {got} bytes, +{got - base} ({100 * (got - base) / base:.1f} %)")
only = size("thunks", thunks() + ["void * lmx_thunks_keep[] = {" + ", ".join(f"(void *)lmx_c{n}" for n in classes.values()) + "};"])
print(f"class thunks alone (and one pointer to each): +{only - base} ({100 * (only - base) / base:.1f} %)")
