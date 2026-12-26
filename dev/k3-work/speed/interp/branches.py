# counts, in the C of the head lookup of a method's list, how each ask ends. branches.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static InterpreterHead \* l_Interpreter_state_group_method_to_ref__?[A-Za-z_]*[0-9a-f]{16}\(InterpreterState \* state, KernelLmx \* group, KernelLmx \* method\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body = s[m.end():end]


def one(old, new):
    global body
    assert body.count(old) == 1, (old, body.count(old))
    body = body.replace(old, new)


one("    unsigned long long print = 0ULL;\n", "    unsigned long long print = 0ULL;\n    hb_on(); hb[0]++; int why = head == 0 ? 3 : (head->cells != method->storage || head->length != method->length) ? 4 : 5;\n")
one("    if ((head->age) == (state->age)) {\n    return head;\n", "    if ((head->age) == (state->age)) {\n    hb[1]++; return head;\n")
one("    (head->age) = (state->age);\n    return head;\n", "    (head->age) = (state->age);\n    hb[2]++; return head;\n")
one("    if (print == (head->print)) {\n", "    if (print == (head->print)) {\n    why = 6;\n")
one("    (head->method) = method;\n", "    hb[why]++; hb_more(method, state, state->head_count);\n    (head->method) = method;\n")
top = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long hb[8]; static int hb_set;
#define HB (1u << 20)
static const void *hb_m[HB], *hb_s[HB]; static unsigned long hb_nm, hb_ns, hb_first, hb_total;
static void hb_put(const void **t, unsigned long *n, const void *p) { unsigned long h = (((unsigned long) p) >> 4) * 2654435761u & (HB - 1); while (t[h] && t[h] != p) h = (h + 1) & (HB - 1); if (!t[h] && *n < HB / 2) { t[h] = p; (*n)++; } }
static void hb_more(const void *m, const void *st, unsigned long count) { hb_put(hb_m, &hb_nm, m); hb_put(hb_s, &hb_ns, st); if (count == 0) hb_first++; hb_total += count; }
static void hb_say(void) { fprintf(stderr, "heads different-methods %lu different-states %lu new-with-empty-table %lu mean-held-at-new %lu\\n", hb_nm, hb_ns, hb_first, hb[3] ? hb_total / hb[3] : 0); fprintf(stderr, "heads asks %llu same-age %llu checked-and-kept %llu new %llu cells-or-length %llu print-differs %llu names-differ %llu\\n", hb[0], hb[1], hb[2], hb[3], hb[4], hb[5], hb[6]); }
static void hb_on(void) { if (!hb_set) { hb_set = 1; atexit(hb_say); } }
"""
out = s[:m.end()] + body + s[end:]
r = re.search(r"^static int l_Interpreter_arena_group_method_arguments[A-Za-z_]*[0-9a-f]{16}\([^\n;]*\)\n\{\n", out, re.M)
assert r, "no run"
out = out[:r.end()] + "    hb_run(__builtin_return_address(0));\n" + out[r.end():]
runs = """static void *hr_at[64]; static unsigned long hr_n[64], hr_all; static void hr_say(void) { int i; fprintf(stderr, "runs %lu\\n", hr_all); for (i = 0; i < 64 && hr_at[i]; i++) fprintf(stderr, "runfrom %p %lu\\n", hr_at[i], hr_n[i]); }
static void hb_run(void *a) { int i; if (!hr_all++) atexit(hr_say); for (i = 0; i < 64; i++) { if (!hr_at[i]) hr_at[i] = a; if (hr_at[i] == a) { hr_n[i]++; return; } } }
"""
open(sys.argv[2], "w").write(top + runs + out)
