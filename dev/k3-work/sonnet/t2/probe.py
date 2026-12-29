#!/usr/bin/env python3
# What does the translator's reading of its own unit cost (T2: is it needed at all)? Usage: python3 -I probe.py LMX.C
# The C of a tool is mended in place: the reading back (Translator arena_bytes_count_name_out_out_to_int read: a text read and built in the caller's arena), the
# printer of the unit (L1Unit write) and the translation's entry (Translator arena_entries_phase_to_ref_lmx run) print their time, sizes and the arena's growth to the
# standard error. Build the mended C with the C's own flags; `T2` lines come with the translation
import re
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def parameters(listed):
    names = []
    for one in listed.split(","):
        names.append(one.strip().split()[-1].lstrip("*"))
    return ", ".join(names)


helper = """
#include <time.h>
static double lm_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000.0 + t.tv_nsec / 1e6; }
static size_t lm_used(KernelArena * a) { size_t u = 0; if (a) { for (KernelChunk * c = a->first; c; c = c->next) u += c->used; for (KernelChunk * c = a->eternal_first; c; c = c->next) u += c->used; } return u; }
"""
tail = []


def wrap(pattern, label, report):
    global text
    found = re.search(r"(?m)^static (int|char \*|KernelLmx \*) (l_%s_[0-9a-f]{16})\((.*)\)\n\{" % pattern, text)
    if not found:
        print("not found: " + pattern)
        return
    kind, name, listed = found.group(1), found.group(2), found.group(3)
    text = text[:found.start()] + "static %s lm_%s(%s)\n{" % (kind, label, listed) + text[found.end():]
    call = parameters(listed)
    tail.append("\nstatic %s %s(%s)\n{\n    double from = lm_now();\n    size_t had = lm_used(arena);\n    %s answer = lm_%s(%s);\n    %s\n    return answer;\n}\n" % (kind, name, listed, kind, label, call, report))
    print("wrapped " + name)


wrap("Translator_arena_bytes_count_name_out_ou", "read", 'fprintf(stderr, "T2 read name=%s bytes=%zu ms=%.1f arena=+%zu\\n", name, count, lm_now() - from, lm_used(arena) - had);')
wrap("L1Unit_write[a-z_]*", "write", 'fprintf(stderr, "T2 print ms=%.1f arena=+%zu chars=%zu\\n", lm_now() - from, lm_used(arena) - had, answer ? strlen(answer) : 0);')
wrap("Translator_arena_entries_phase_to_ref_lm", "entries", 'fprintf(stderr, "T2 whole ms=%.1f arena=+%zu\\n", lm_now() - from, lm_used(arena) - had);')
last = [m.end() for m in re.finditer(r"(?m)^typedef struct (\w+) \1;$", text)][-1]
text = text[:last] + "\n#include <stdio.h>\n#include <string.h>\n" + text[last:]
# the helper stands before the first wrapper's use, after the types
first = text.index("static int lm_read(") if "static int lm_read(" in text else len(text)
text = text[:first] + helper + text[first:] + "".join(tail)
open(path, "w", encoding="utf-8").write(text)
