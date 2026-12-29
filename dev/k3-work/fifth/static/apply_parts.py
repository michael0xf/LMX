# apply_parts.py TREE — a TRIAL patch, never part of a version (PAGE-72-1.md, point 3): with LMX_PARTS=<file> the tool appends to that file every piece of text it gives
# the builder, in the order it gives them: a mark line `### part <n> <root|frame> <bytes>` and the bytes themselves. root: the piece is appended to the root of the
# graph; frame: into the Structure of a framed package, the one the last root piece added. Without the variable the tool does what it did.
import io, os, re, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "tool.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
rows = raw.replace("\r\n", "\n").split("\n")

# target, the bytes, their count: the arguments of each appending call of the tool, as written (refs/opus/233D)
SITES = [
    ("arena root head\\bytes head\\used ", "root", "head\\bytes", "head\\used"),
    ("arena frame bytes size ", "frame", "bytes", "size"),
    ("arena root line\\bytes line\\used ", "root", "line\\bytes", "line\\used"),
    ("arena root head_text\\bytes head_text\\used ", "root", "head_text\\bytes", "head_text\\used"),
    ("arena frame texts[k] sizes[k] ", "frame", "texts[k]", "sizes[k]"),
    ("arena frame face_text\\bytes face_text\\used ", "frame", "face_text\\bytes", "face_text\\used"),
    ("arena root whole\\bytes + started whole\\used - started ", "root", "whole\\bytes + started", "whole\\used - started"),
    ("arena root own\\bytes own\\used ", "root", "own\\bytes", "own\\used"),
]
calls = [i for i, r in enumerate(rows) if "_refusal\\continued(" in r and not r.strip().startswith("#")]
assert len(calls) == 9, ("appending calls", len(calls))
found = 0
for n, i in reversed(list(enumerate(calls))):
    line = rows[i]
    site = [s for s in SITES if "continued(" + s[0] in line]
    assert len(site) == 1, (i + 1, line.strip())
    _, target, what, count = site[0]
    pad = line[: len(line) - len(line.lstrip())]
    name = "parts_%d" % n
    block = ["%s :@char c.getenv(\"LMX_PARTS\")" % name,
             "if: %s != 0" % name,
             "    %s_out :@ Platform\\path_mode\\open(%s \"ab\")" % (name, name),
             "    if: %s_out != 0" % name,
             "        c.fprintf(%s_out \"\\n### part %d %s %%lu\\n\" (cast: (ulong) (%s)))" % (name, n, target, count),
             "        c.fwrite(%s 1U (cast: (size_t) (%s)) %s_out)" % (what, count, name),
             "        c.fclose(%s_out)" % name]
    rows[i:i] = [pad + b for b in block]
    found += 1
assert found == 9
io.open(path, "w", encoding="utf-8", newline="").write("\n".join(rows).replace("\n", nl))
print("applied parts trial: 9 appending calls write their text where LMX_PARTS says")
