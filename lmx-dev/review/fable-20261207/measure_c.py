"""Count searches, locks, callbacks and by-name lookups in a C unit emitted by the bootstrap translator.

usage: python -B measure_c.py TRANSLATED.c

The input is the `translated.c` of a kernel-draft verification run (build2/kernel-draft/verification-*/build/)
or the output of emit.py for one probe.  Nothing is compiled or executed.
"""
import collections
import re
import sys

text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
lines = text.split("\n")
print("C lines: %d | bytes: %d" % (len(lines), len(text)))

TOTALS = (
    ("lm_find( sites (walk of the activation list)", r"\blm_find\("),
    ("lm_bound( sites (walk of the binding list)", r"\blm_bound\("),
    ("get_* calls (a DATA field read through a getter)", r"\bget_l_[A-Za-z0-9_]+\(e\)"),
    ("owner address recomputed from the root", r"e->root->storage\["),
    ("call_* wrappers defined", r"^static [^\n;]*\bcall_l_[A-Za-z0-9_]+\([^;\n]*\) \{"),
    ("native_* resolvers defined (linear table scan)",
     r"^static Native_l_[A-Za-z0-9_]+ native_l_[A-Za-z0-9_]+\(LmContext \*e, Lmx \*target\) \{"),
    ("native_* resolver call sites", r"\bnative_l_[A-Za-z0-9_]+\(e, "),
    ("rows of the native table", r"lm_append\(e, e->native, row\)"),
    ("lm_gate_enter( sites", r"\blm_gate_enter\("),
    ("lm_callback_create( sites", r"\blm_callback_create\("),
    ("by-name TYPE lookups lm_type*(e, \"...\")", r"\blm_type(?:_target|_full)?\(e, \""),
    ("#define LMX_CALLBACKS 1", r"#define LMX_CALLBACKS 1"),
)
for label, pattern in TOTALS:
    print("%-52s %8d" % (label, len(re.findall(pattern, text, re.M))))

HEAD = re.compile(r"^static [^;]*?\b((?:call|body|get|frame|native)_l_|lm_fill_scope_|lm_build_graph"
                  r"|lm_register_methods)[A-Za-z0-9_]*\([^;]*\) \{$")
PER_KIND = (("lm_find", r"\blm_find\("), ("lm_bound", r"\blm_bound\("),
            ("lm_type", r"\blm_type(?:_target|_full)?\(e, \""), ("lm_array", r"\blm_array\("),
            ("lm_record", r"\blm_record\("), ("lm_structure", r"\blm_structure\("), ("root", r"e->root->storage\["))
kind = None
sizes = collections.Counter()
stats = collections.defaultdict(collections.Counter)
for line in lines:
    head = HEAD.match(line)
    if head:
        kind = head.group(1)
    elif line.startswith("static ") and line.endswith("{"):
        kind = None
    if kind is None:
        continue
    sizes[kind] += 1
    for name, pattern in PER_KIND:
        found = len(re.findall(pattern, line))
        if found:
            stats[kind][name] += found
print()
print("%-22s %8s" % ("function kind", "lines") + "".join(" %12s" % name for name, _ in PER_KIND))
for name, count in sizes.most_common():
    print("%-22s %8d" % (name, count) + "".join(" %12d" % stats[name][key] for key, _ in PER_KIND))
