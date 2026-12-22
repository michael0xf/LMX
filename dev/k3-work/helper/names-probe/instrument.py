#!/usr/bin/env python3
"""instrument.py (helper, 22 December 2026): makes the two copies of the generated C of the tool that the names probe needs.
It works on a COPY of the generated C only (the LMX sources are not changed).

usage: instrument.py BASE_C OUT_DIR

  instr.c  the copy with probe counters in l_Names_name_index_address_find (calls, hits, misses, the probes of each call as a
           histogram, the distinct addresses, the calls that ask the same address as the call before, with the frame chain of
           those calls, and the rows and slots of each table); main is wrapped so that the counters are written at the end
           to NAMES_PROBE_OUT (default names-probe.txt). The lookup itself is unchanged.
  a.c      the copy with the hash of the address replaced by the full 64-bit mix (x ^= x >> 33; x *= C1; x ^= x >> 33;
           x *= C2; x ^= x >> 33) -- experiment A; nothing else changes.
"""
import os
import sys

FIND_DEF = ("static KernelLmx * l_Names_name_index_address_find_10570ed9e81fd241(KernelNameIndex * index, void * address)\n{\n")
NEXT_DEF = ("\nstatic int l_Names_arena_name_index_widen_addresses_d0370470df06043d(KernelArena * arena, KernelNameIndex * index)\n{")
HASH_DEF = ("static size_t l_Names_address_to_size_t_hash_2f6dfc3c084a5144(void * address)\n{\n"
            "    size_t word = ((((size_t)((((uintptr_t)address)))))) / sizeof(void *);\n"
            "    size_t mixed = word * 2654435761U;\n"
            "    return (mixed ^ (mixed >> 15U)) ^ (mixed >> 31U);\n}\n")
HASH_FULL = ("static size_t l_Names_address_to_size_t_hash_2f6dfc3c084a5144(void * address)\n{\n"
             "    uint64_t h = (uint64_t) (uintptr_t) address;\n"
             "    h ^= h >> 33;\n"
             "    h *= 0xff51afd7ed558ccdULL;\n"
             "    h ^= h >> 33;\n"
             "    h *= 0xc4ceb9fe1a85ec53ULL;\n"
             "    h ^= h >> 33;\n"
             "    return (size_t) h;\n}\n")
MAIN_DEF = "int main(int argc, char ** argv)\n{\n"

PRELUDE = ("/* instrumented copy (helper, 22 December 2026): probe counters in the address lookup; see instrument.py */\n"
           "#include <stdio.h>\n#include <stdlib.h>\n#include <stdint.h>\n")

PROBE_BLOCK = r'''
#define PROBE_SET_SIZE (1UL << 22)
#define PROBE_CHAINS 4096
static uintptr_t *probe_set;
static unsigned long long probe_calls, probe_hits, probe_misses, probe_fullscan;
static unsigned long long probe_examined_sum, probe_examined_max, probe_distinct, probe_repeats, probe_overflow;
static unsigned long long probe_hist_all[5], probe_hist_hit[5], probe_hist_miss[5];
static uintptr_t probe_last;
static int probe_tables;
static void *probe_table_ptr[64];
static unsigned long long probe_table_calls[64];
static size_t probe_table_rows[64], probe_table_mask[64];
static uintptr_t probe_chain_key[PROBE_CHAINS][4];
static unsigned long long probe_chain_count[PROBE_CHAINS];
static int probe_chain_used;

static void probe_bucket(unsigned long long *hist, unsigned long long examined)
{
    if (examined <= 1ULL) {
        hist[0] = hist[0] + 1ULL;
    } else if (examined <= 4ULL) {
        hist[1] = hist[1] + 1ULL;
    } else if (examined <= 16ULL) {
        hist[2] = hist[2] + 1ULL;
    } else if (examined <= 256ULL) {
        hist[3] = hist[3] + 1ULL;
    } else {
        hist[4] = hist[4] + 1ULL;
    }
}

static void probe_chain_note(void **fp)
{
    uintptr_t k[4];
    unsigned long long h = 0ULL;
    int j, n, slot;
    void **f = fp;
    for (j = 0; j < 4; j++) {
        if (f == 0) {
            k[j] = 0;
            continue;
        }
        k[j] = (uintptr_t) f[1];
        f = (void **) f[0];
    }
    for (j = 0; j < 4; j++) {
        h = h * 1000003ULL + (unsigned long long) k[j];
    }
    slot = (int) (h % PROBE_CHAINS);
    for (n = 0; n < PROBE_CHAINS; n++) {
        int p = (slot + n) % PROBE_CHAINS;
        if (probe_chain_count[p] == 0ULL) {
            for (j = 0; j < 4; j++) {
                probe_chain_key[p][j] = k[j];
            }
            probe_chain_count[p] = 1ULL;
            probe_chain_used++;
            return;
        }
        if (probe_chain_key[p][0] == k[0] && probe_chain_key[p][1] == k[1] &&
            probe_chain_key[p][2] == k[2] && probe_chain_key[p][3] == k[3]) {
            probe_chain_count[p] = probe_chain_count[p] + 1ULL;
            return;
        }
    }
}

static void probe_note_call(KernelNameIndex *index, void *address, void **fp)
{
    uintptr_t key = (uintptr_t) address;
    size_t at, i;
    int t;
    probe_calls++;
    if (probe_set == 0) {
        probe_set = (uintptr_t *) calloc(PROBE_SET_SIZE, sizeof(uintptr_t));
    }
    if (probe_set != 0) {
        at = (size_t) (((key >> 3) * 0x9E3779B97F4A7C15ULL) >> (64 - 22));
        for (i = 0; i < PROBE_SET_SIZE; i++) {
            size_t p = (at + i) & (PROBE_SET_SIZE - 1);
            if (probe_set[p] == 0) {
                probe_set[p] = key;
                probe_distinct++;
                break;
            }
            if (probe_set[p] == key) {
                break;
            }
        }
        if (i >= PROBE_SET_SIZE) {
            probe_overflow++;
        }
    }
    if (key == probe_last) {
        probe_repeats++;
        probe_chain_note(fp);
    }
    probe_last = key;
    for (t = 0; t < probe_tables; t++) {
        if (probe_table_ptr[t] == (void *) index) {
            break;
        }
    }
    if (t == probe_tables && probe_tables < 64) {
        probe_table_ptr[t] = (void *) index;
        probe_tables++;
    }
    if (t < 64) {
        probe_table_calls[t] = probe_table_calls[t] + 1ULL;
        probe_table_rows[t] = index->count;
        probe_table_mask[t] = index->mask;
    }
}

static void probe_note_result(int outcome, unsigned long long examined)
{
    probe_examined_sum = probe_examined_sum + examined;
    if (examined > probe_examined_max) {
        probe_examined_max = examined;
    }
    probe_bucket(probe_hist_all, examined);
    if (outcome == 1) {
        probe_hits++;
        probe_bucket(probe_hist_hit, examined);
    } else {
        probe_misses++;
        probe_bucket(probe_hist_miss, examined);
        if (outcome == 3) {
            probe_fullscan++;
        }
    }
}

static void probe_dump(void)
{
    const char *path = getenv("NAMES_PROBE_OUT");
    FILE *f;
    int t, j, p;
    if (path == 0) {
        path = "names-probe.txt";
    }
    f = fopen(path, "w");
    if (f == 0) {
        return;
    }
    fprintf(f, "calls %llu hits %llu misses %llu fullscan %llu distinct %llu repeats_in_a_row %llu set_overflow %llu\n",
            probe_calls, probe_hits, probe_misses, probe_fullscan, probe_distinct, probe_repeats, probe_overflow);
    fprintf(f, "examined_mean %.4f examined_max %llu\n",
            probe_calls ? (double) probe_examined_sum / (double) probe_calls : 0.0, probe_examined_max);
    fprintf(f, "buckets 1 2-4 5-16 17-256 more\n");
    fprintf(f, "hist_all");
    for (j = 0; j < 5; j++) fprintf(f, " %llu", probe_hist_all[j]);
    fprintf(f, "\nhist_hit");
    for (j = 0; j < 5; j++) fprintf(f, " %llu", probe_hist_hit[j]);
    fprintf(f, "\nhist_miss");
    for (j = 0; j < 5; j++) fprintf(f, " %llu", probe_hist_miss[j]);
    fprintf(f, "\n");
    for (t = 0; t < probe_tables; t++) {
        fprintf(f, "table %d calls %llu rows %zu slots %zu load %.4f\n", t, probe_table_calls[t],
                probe_table_rows[t], probe_table_mask[t] + 1, (double) probe_table_rows[t] / (double) (probe_table_mask[t] + 1));
    }
    fprintf(f, "chains_distinct %d\n", probe_chain_used);
    for (p = 0; p < PROBE_CHAINS; p++) {
        if (probe_chain_count[p] != 0ULL) {
            fprintf(f, "chain %llu %llx %llx %llx %llx\n", probe_chain_count[p],
                    (unsigned long long) probe_chain_key[p][0], (unsigned long long) probe_chain_key[p][1],
                    (unsigned long long) probe_chain_key[p][2], (unsigned long long) probe_chain_key[p][3]);
        }
    }
    fclose(f);
}

'''

NEW_FIND = r'''static KernelLmx * l_Names_name_index_address_find_10570ed9e81fd241(KernelNameIndex * index, void * address)
{
    size_t at = l_Names_address_to_size_t_hash_2f6dfc3c084a5144(address) & (index->mask);
    size_t tries = 0U;
    unsigned long long examined = 0ULL;
    int outcome = 0;
    KernelLmx * result = 0;
    probe_note_call(index, address, (void **) __builtin_frame_address(0));
    while (tries <= (index->mask)) {
    KernelLmx * held = (((KernelLmx *)(index->slots[at])));
    examined = examined + 1ULL;
    if (held == 0) {
    outcome = 2;
    break;
    }
    KernelAssociationFields * fields = (((KernelAssociationFields *)(held->storage)));
    if ((fields->key[0]) == address) {
    outcome = 1;
    result = held;
    break;
    }
    at = ((at + 1U) & (index->mask));
    tries = (tries + 1U);
    }
    if (outcome == 0) {
    outcome = 3;
    }
    probe_note_result(outcome, examined);
    return result;
}
'''

WRAPPER = r'''
int lmx_main_real(int argc, char ** argv);
int main(int argc, char ** argv)
{
    int code = lmx_main_real(argc, argv);
    probe_dump();
    return code;
}
'''


def take(text, old, new, count=1):
    found = text.count(old)
    if found != count:
        sys.exit("pattern found %d times, expected %d: %r" % (found, count, old[:70]))
    return text.replace(old, new)


def main():
    base_path, out_dir = sys.argv[1], sys.argv[2]
    src = open(base_path, encoding="utf-8").read()
    os.makedirs(out_dir, exist_ok=True)

    a = src.index(FIND_DEF)
    b = src.index(NEXT_DEF, a)
    instr = src[:a] + PROBE_BLOCK + NEW_FIND + src[b:]
    instr = take(instr, MAIN_DEF, "int lmx_main_real(int argc, char ** argv)\n{\n")
    instr = PRELUDE + instr + WRAPPER
    open(os.path.join(out_dir, "instr.c"), "w", encoding="utf-8", newline="\n").write(instr)

    a_src = take(src, HASH_DEF, HASH_FULL)
    open(os.path.join(out_dir, "a.c"), "w", encoding="utf-8", newline="\n").write(a_src)
    print("written: instr.c and a.c in %s" % out_dir)


if __name__ == "__main__":
    main()
