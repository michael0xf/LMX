"""On the C of the probe (the output of mk_probe.py), a COPY only: every arena allocation made while the program loads takes pages of
its own, so the first fault on a page says exactly one object read, and the page stays open (the mode of pages). Chunks are large
while loading, so their number stays small. A refused mprotect ends the run with a message instead of faulting for ever."""
import sys

path = sys.argv[1]
if not path.startswith("/tmp/k3-coder-gate/tool/"):
    sys.exit("not a probe copy of coder: " + path)
text = open(path, encoding="utf-8", newline="").read()


def put(old, new):
    global text
    if text.count(old) != 1:
        sys.exit("anchor found %d times: %r" % (text.count(old), old))
    text = text.replace(old, new)


put("void * lmx_probe_allocate(size_t bytes);\nint main(", "void * lmx_probe_allocate(size_t bytes);\nint lmx_probe_loaded = 0;\nunsigned long lmx_probe_seq = 0, lmx_probe_parts = 0, lmx_probe_part = 0, lmx_probe_mine = 0;\nuintptr_t * lmx_probe_own = 0;\nsize_t lmx_probe_own_count = 0;\nint main(")
put("    size_t capacity = arena->chunk_size;\n",
    "    size_t capacity = lmx_probe_loaded ? arena->chunk_size : (size_t) 16777216;\n")
put("    size_t remainder = ((((size_t)((((uintptr_t)start)))))) & (lm_alignment[0] - 1U);\n"
    "    size_t padding = (lm_alignment[0] - remainder) & (lm_alignment[0] - 1U);\n",
    "    if (lmx_probe_parts == 0) {\n"
    "        lmx_probe_parts = getenv(\"LMX_PROBE_PARTS\") != 0 ? strtoul(getenv(\"LMX_PROBE_PARTS\"), 0, 10) : 1UL;\n"
    "        lmx_probe_part = getenv(\"LMX_PROBE_PART\") != 0 ? strtoul(getenv(\"LMX_PROBE_PART\"), 0, 10) : 0UL;\n"
    "    }\n"
    "    int own = !lmx_probe_loaded && (lmx_probe_seq % lmx_probe_parts) == lmx_probe_part;\n"
    "    size_t wanted = (own && lm_alignment[0] < 4096U) ? (size_t) 4096U : lm_alignment[0];\n"
    "    size_t remainder = ((((size_t)((((uintptr_t)start)))))) & (wanted - 1U);\n"
    "    size_t padding = (wanted - remainder) & (wanted - 1U);\n")
put("    (chunk->used) = ((from + padding) + lm_count[0]);\n",
    "    (chunk->used) = ((from + padding) + lm_count[0]);\n"
    "    if (!lmx_probe_loaded) {\n"
    "        lmx_probe_seq++;\n"
    "    }\n"
    "    if (own) {\n"
    "        lmx_probe_mine++;\n"
    "        if (lmx_probe_own == 0) {\n"
    "            lmx_probe_own = (uintptr_t *) calloc(4000000UL, sizeof(uintptr_t));\n"
    "        }\n"
    "        uintptr_t page;\n"
    "        for (page = (uintptr_t) (start + padding) & ~((uintptr_t) 4095U); lmx_probe_own != 0 && page < (uintptr_t) (start + padding) + lm_count[0] && lmx_probe_own_count < 4000000UL; page += 4096U) {\n"
    "            lmx_probe_own[lmx_probe_own_count++] = page;\n"
    "        }\n"
    "        size_t rounded = (chunk->used + 4095U) & ~((size_t) 4095U);\n"
    "        chunk->used = rounded > chunk->capacity ? chunk->capacity : rounded;\n"
    "    }\n")
put('    setting = getenv("LMX_PROBE_EXACT");\n', '    lmx_probe_loaded = 1;\n    fprintf(stderr, "probe: %lu allocations while loading, %lu of them on pages of their own (part %lu of %lu)\\n", lmx_probe_seq, lmx_probe_mine, lmx_probe_part, lmx_probe_parts);\n    setting = getenv("LMX_PROBE_EXACT");\n')
put("        probe_failures++;\n    }\n    if (probe_exact && probe_step_limit",
    '        write(2, "probe: mprotect failed\\n", 23);\n        _exit(99);\n    }\n    if (probe_exact && probe_step_limit')
put("""    probe_chain(probe_arena->first, probe_arena->last, 1);
    probe_chain(probe_arena->eternal_first, probe_arena->eternal_last, 1);
""", """    if (lmx_probe_parts > 1) {
        probe_pages = (uintptr_t *) calloc(lmx_probe_own_count + 1, sizeof(uintptr_t));
        probe_tags = (unsigned char *) calloc(lmx_probe_own_count + 1, 1);
        if (probe_pages == 0 || probe_tags == 0) {
            _exit(98);
        }
        for (i = 0; i < lmx_probe_own_count; i++) {
            probe_pages[i] = lmx_probe_own[i];
            probe_tags[i] = 1;
        }
        probe_page_count = lmx_probe_own_count;
        probe_page_room = lmx_probe_own_count + 1;
    } else {
    probe_chain(probe_arena->first, probe_arena->last, 1);
    probe_chain(probe_arena->eternal_first, probe_arena->eternal_last, 1);
""")
put("""        probe_chain(probe_canonical->eternal_first, probe_canonical->eternal_last, 2);
    }
""", """        probe_chain(probe_canonical->eternal_first, probe_canonical->eternal_last, 2);
    }
    }
""")
open(path, "w", encoding="utf-8", newline="").write(text)
print("patched " + path)
