#!/usr/bin/env python3
"""instrument_chains.py (helper, 22 December 2026): instrument.py with one addition: every call of name_index_address_find is
counted by the chain of its eight nearest return addresses (the frame chain of the probe), in a table of 65536 chains. probe_dump
writes one line per chain: `site <count> <a0> <a1> <a2> <a3> <a4>` (hexadecimal; a0 is the return address into the immediate
caller of the lookup). The lookup and the output of the tool do not change. Name the addresses with analyze_chains.py.
usage: instrument_chains.py TOOL_C OUT_DIR (as instrument.py)."""
import sys

import instrument as I

block = I.PROBE_BLOCK

block = I.take(block, "static int probe_chain_used;\n",
               "static int probe_chain_used;\n"
               "#define PROBE_SITES 65536\n"
               "static uintptr_t probe_site_key[PROBE_SITES][8];\n"
               "static unsigned long long probe_site_count[PROBE_SITES];\n"
               "static void probe_note_site(void **fp)\n"
               "{\n"
               "    uintptr_t ret[8];\n"
               "    unsigned long long h = 0ULL;\n"
               "    void **f = fp;\n"
               "    size_t at, i;\n"
               "    int k;\n"
               "    for (k = 0; k < 8; k++) {\n"
               "        ret[k] = (uintptr_t) (f == 0 ? 0 : f[1]);\n"
               "        f = (void **) (f == 0 ? 0 : f[0]);\n"
               "    }\n"
               "    for (k = 0; k < 8; k++) {\n"
               "        h = (h ^ (unsigned long long) ret[k]) * 0x100000001B3ULL;\n"
               "    }\n"
               "    at = (size_t) (h >> (64 - 16));\n"
               "    for (i = 0; i < PROBE_SITES; i++) {\n"
               "        size_t p = (at + i) & (PROBE_SITES - 1);\n"
               "        int same = 1;\n"
               "        if (probe_site_count[p] == 0ULL) {\n"
               "            for (k = 0; k < 8; k++) probe_site_key[p][k] = ret[k];\n"
               "            probe_site_count[p] = 1ULL;\n"
               "            return;\n"
               "        }\n"
               "        for (k = 0; k < 8; k++) {\n"
               "            if (probe_site_key[p][k] != ret[k]) same = 0;\n"
               "        }\n"
               "        if (same) {\n"
               "            probe_site_count[p] = probe_site_count[p] + 1ULL;\n"
               "            return;\n"
               "        }\n"
               "    }\n"
               "}\n")

block = I.take(block, "    probe_calls++;\n", "    probe_calls++;\n    probe_note_site(fp);\n")

block = I.take(block, "    fclose(f);\n}\n",
               "    for (p = 0; p < PROBE_SITES; p++) {\n"
               "        if (probe_site_count[p] != 0ULL) {\n"
               "            fprintf(f, \"site %llu %llx %llx %llx %llx %llx %llx %llx %llx\\n\", probe_site_count[p],\n"
               "                    (unsigned long long) probe_site_key[p][0], (unsigned long long) probe_site_key[p][1],\n"
               "                    (unsigned long long) probe_site_key[p][2], (unsigned long long) probe_site_key[p][3],\n"
               "                    (unsigned long long) probe_site_key[p][4], (unsigned long long) probe_site_key[p][5],\n"
               "                    (unsigned long long) probe_site_key[p][6], (unsigned long long) probe_site_key[p][7]);\n"
               "        }\n"
               "    }\n"
               "    fclose(f);\n}\n")

I.PROBE_BLOCK = block

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: instrument_chains.py TOOL_C OUT_DIR")
    I.main()
