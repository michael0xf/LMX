# how often structure_typed is handed a value that is no characters record, and what byte it would read: probe.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static KernelLmx \* (l_Walk_state_name_to_ref_lmx_structure_typ_[0-9a-f]+)\(WalkState \* state, KernelLmx \* name\)\n\{\n", s, re.M)
assert m
chars = re.search(r"l_Types_arena_to_ref_lmx_characters_[0-9a-f]+", s)[0]
typeof = re.search(r"l_Records_value_type_of_[0-9a-f]+", s)[0]
s = s[:m.end()] + "    if (name != 0 && %s((unsigned char *) name) != %s(state->arena) && name->length != 0) pr_note(((unsigned char *) name->storage)[0], name->length);\n" % (typeof, chars) + s[m.end():]
head = """#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
static long pr_n; static long pr_byte[256];
static void pr_report(void) { fprintf(stderr, "non-name heads %ld; first bytes:", pr_n); for (int i = 0; i < 256; i++) if (pr_byte[i]) fprintf(stderr, " %02x(%c)x%ld", i, i > 32 && i < 127 ? i : '.', pr_byte[i]); fprintf(stderr, "\\n"); }
static void pr_note(int byte, size_t length) { if (pr_n++ == 0) atexit(pr_report); pr_byte[byte & 255]++; }
"""
open(sys.argv[2], "w").write(head + s)
