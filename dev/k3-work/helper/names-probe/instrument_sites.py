#!/usr/bin/env python3
"""instrument_sites.py (helper, 22 December 2026): instrument.py with one addition: every call of name_index_address_find is
counted by its immediate caller's return address (fp[1] of the probe's frame), in a table of 8192 sites. probe_dump writes one line
per site: `site <count> <address in hex>`. The lookup and the output of the tool do not change. Attribute the sites with
analyze_sites.py (addr2line of the -g binary). usage: instrument_sites.py TOOL_C OUT_DIR (as instrument.py)."""
import sys

import instrument as I

block = I.PROBE_BLOCK

block = I.take(block, "static int probe_chain_used;\n",
               "static int probe_chain_used;\n"
               "#define PROBE_SITES 8192\n"
               "static uintptr_t probe_site_key[PROBE_SITES];\n"
               "static unsigned long long probe_site_count[PROBE_SITES];\n"
               "static void probe_note_site(void **fp)\n"
               "{\n"
               "    uintptr_t ret = (uintptr_t) fp[1];\n"
               "    size_t at = (size_t) (((unsigned long long) ret * 0x9E3779B97F4A7C15ULL) >> (64 - 13));\n"
               "    size_t i;\n"
               "    for (i = 0; i < PROBE_SITES; i++) {\n"
               "        size_t p = (at + i) & (PROBE_SITES - 1);\n"
               "        if (probe_site_count[p] == 0ULL) {\n"
               "            probe_site_key[p] = ret;\n"
               "            probe_site_count[p] = 1ULL;\n"
               "            return;\n"
               "        }\n"
               "        if (probe_site_key[p] == ret) {\n"
               "            probe_site_count[p] = probe_site_count[p] + 1ULL;\n"
               "            return;\n"
               "        }\n"
               "    }\n"
               "}\n")

block = I.take(block, "    probe_calls++;\n", "    probe_calls++;\n    probe_note_site(fp);\n")

block = I.take(block, "    fclose(f);\n}\n",
               "    for (p = 0; p < PROBE_SITES; p++) {\n"
               "        if (probe_site_count[p] != 0ULL) {\n"
               "            fprintf(f, \"site %llu %llx\\n\", probe_site_count[p], (unsigned long long) probe_site_key[p]);\n"
               "        }\n"
               "    }\n"
               "    fclose(f);\n}\n")

I.PROBE_BLOCK = block

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: instrument_sites.py TOOL_C OUT_DIR")
    I.main()
