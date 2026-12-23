#!/usr/bin/env python3
# dev/k3-work/mac-haiku/measure/make_scratch.py (mac-haiku, 23 December 2026, for mac's measure of the table of native entries): from one
# generated C file and the JSON that count_natives.py wrote for it, writes two scratch C files into the output folder: without.c (a copy of
# the kernel's C, unchanged) and with.c (the same copy with code appended): a constant array of {method, thunk} rows, one row per l_
# definition, and one thunk per distinct C signature. Each thunk makes one real call of a representative method of its signature; its
# actuals[i] points to the value of parameter i, and result points to the storage of the return value. The kernel's C file is only read.
#   python3 -B dev/k3-work/mac-haiku/measure/make_scratch.py <the generated C file> <the JSON> <the output folder>
import json
import pathlib
import shutil
import sys


def thunk(index, sig, rep):
    args = ", ".join(f"*({t} *)actuals[{i}]" for i, t in enumerate(sig["params"]))
    call = f"{rep}({args})"
    if sig["ret"] == "void":
        body = f"    {call};\n"
    else:
        body = f"    *({sig['ret']} *)result = {call};\n"
    return (f"static int lmx_measure_t{index}(void ** actuals, void * result, void * failure) {{\n"
            + body + "    return 0;\n}\n")


def main(c_path, json_path, out_dir):
    data = json.loads(pathlib.Path(json_path).read_text(encoding="utf-8"))
    sigs = data["signatures"]
    rows = data["rows"]
    rep = {}
    for r in rows:
        rep.setdefault(r["sig"], r["name"])
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(c_path, out / "without.c")
    block = [
        "",
        "/* measure (mac-haiku, 23 December 2026): the table of native entries as a constant array of {method, thunk} rows, one row",
        "   per l_ definition, and one thunk per distinct C signature; each thunk makes one real call of a representative method of",
        "   its signature. Appended to a copy of the kernel's C; the kernel's own C is not changed. */",
        "typedef struct { void * method; void * thunk; } lmx_measure_row;",
    ]
    for s in sigs:
        block.append(f"static int lmx_measure_t{s['index']}(void ** actuals, void * result, void * failure);")
    block.append(f"static const lmx_measure_row lmx_measure_table[{len(rows)}] = {{")
    for r in rows:
        block.append(f"    {{ (void *){r['name']}, (void *)lmx_measure_t{r['sig']} }},")
    block.append("};")
    block.append("void * lmx_measure_keep(void) { return (void *)lmx_measure_table; }")
    for s in sigs:
        block.append(thunk(s["index"], s, rep[s["index"]]))
    text = pathlib.Path(c_path).read_text(encoding="utf-8", errors="replace")
    (out / "with.c").write_text(text + "\n" + "\n".join(block) + "\n", encoding="utf-8")
    print(f"rows: {len(rows)}  thunks: {len(sigs)}")
    print(f"without: {out / 'without.c'}")
    print(f"with:    {out / 'with.c'}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
