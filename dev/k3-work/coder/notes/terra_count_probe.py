#!/usr/bin/env python3
"""Instrument the pinned translator C in an isolated copy, never the product.

Usage: python3 terra_count_probe.py INPUT_C OUTPUT_C ABSOLUTE_REPORT_PATH
The generated program writes same-thread checkpoints; a timeout can leave only
the last checkpoint, so its counters describe a prefix, not a completed run.
The counters assume a single executing thread, as in this translator run; a
multithreaded execution requires a different, thread-safe instrumenter.
"""
import json
import re
import sys
from pathlib import Path


def once(text, old, new):
    count = text.count(old)
    if count != 1:
        raise ValueError(f"expected one match, got {count}: {old[:100]!r}")
    return text.replace(old, new, 1)


def edit_function(text, signature, next_signature, transform):
    start = text.index(signature + "\n{")
    end = text.index(next_signature + "\n{", start)
    block = text[start:end]
    return text[:start] + transform(block) + text[end:]


if len(sys.argv) != 4:
    raise SystemExit(__doc__)
source, destination, report = map(Path, sys.argv[1:])
if not report.is_absolute():
    raise SystemExit("report path must be absolute")
if source.resolve() == destination.resolve() or destination.exists():
    raise SystemExit("output must be a new file distinct from input")
text = source.read_text(encoding="utf-8")

prefix = r'''
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <stdint.h>
static unsigned long long ct_ext, ct_ext_requested, ct_ext_copied, ct_ext_ok;
static unsigned long long ct_ext_alloc_fail, ct_ext_copy_fail, ct_ext_max, ct_ext_over;
static unsigned long long ct_ext_hist[65536];
static unsigned long long ct_lookup, ct_invalid, ct_fallback, ct_hash, ct_hit, ct_miss;
static unsigned long long ct_lookup_steps, ct_lookup_max, ct_lookup_load_samples;
static unsigned long long ct_lookup_same_range_miss, ct_lookup_different;
static double ct_lookup_load_sum, ct_lookup_load_max;
static unsigned long long ct_enter, ct_insert[2], ct_insert_steps[2], ct_insert_max[2];
static unsigned long long ct_insert_same[2], ct_insert_different[2];
static double ct_insert_load_sum[2], ct_insert_load_max[2];
static unsigned long long ct_rebuilds;
/* Snapshot is one currently accessed table, not an aggregate over all arenas. */
static int ct_snapshot_status;
static unsigned long long ct_snap_capacity, ct_snap_entries, ct_snap_distinct;
static unsigned long long ct_snap_sum, ct_snap_max, ct_snap_over16, ct_snap_bytes;
static void ct_snapshot(void *raw);
static int ct_in_rebuild;
static int ct_atexit_observed;
static time_t ct_last;
static void ct_dump(void) {
    FILE *f = fopen(REPORT_PATH, "w");
    unsigned int i;
    if (!f) return;
    fprintf(f, "scope=instrumented single-thread process; atexit_observed=%d; otherwise checkpoint is a prefix\n", ct_atexit_observed);
    fprintf(f, "ext_calls=%llu requested_old_sum=%llu copied_slots=%llu copy_ok=%llu alloc_fail=%llu copy_fail=%llu old_max=%llu hist_overflow=%llu\n", ct_ext, ct_ext_requested, ct_ext_copied, ct_ext_ok, ct_ext_alloc_fail, ct_ext_copy_fail, ct_ext_max, ct_ext_over);
    fprintf(f, "lookup_calls=%llu invalid=%llu fallback=%llu hashed=%llu hits=%llu misses=%llu examined_slots=%llu max_examined=%llu load_samples=%llu load_sum=%.12g load_max=%.12g\n", ct_lookup, ct_invalid, ct_fallback, ct_hash, ct_hit, ct_miss, ct_lookup_steps, ct_lookup_max, ct_lookup_load_samples, ct_lookup_load_sum, ct_lookup_load_max);
    fprintf(f, "lookup_same_key_range_miss=%llu lookup_different_key=%llu\n", ct_lookup_same_range_miss, ct_lookup_different);
    fprintf(f, "enter_calls=%llu rebuilds=%llu\n", ct_enter, ct_rebuilds);
    for (i = 0; i < 2; ++i) fprintf(f, "insertion_kind=%s count=%llu examined_slots=%llu same_key=%llu different_key=%llu max_examined=%llu load_sum=%.12g load_max=%.12g\n", i ? "rebuild" : "ordinary", ct_insert[i], ct_insert_steps[i], ct_insert_same[i], ct_insert_different[i], ct_insert_max[i], ct_insert_load_sum[i], ct_insert_load_max[i]);
    fprintf(f, "snapshot_scope=last_checkpoint_one_current_table status=%d capacity=%llu entries=%llu distinct_keys=%llu frequency_sum=%llu count_matches=%d mean_multiplicity=%.12g max_multiplicity=%llu keys_over_16=%llu temporary_bytes=%llu\n", ct_snapshot_status, ct_snap_capacity, ct_snap_entries, ct_snap_distinct, ct_snap_sum, ct_snapshot_status == 1 && ct_snap_entries == ct_snap_sum, ct_snap_distinct ? (double)ct_snap_sum / (double)ct_snap_distinct : 0.0, ct_snap_max, ct_snap_over16, ct_snap_bytes);
    fprintf(f, "snapshot_status_codes: 0=not_taken 1=ok 2=invalid_or_overflow 3=allocation_failure 4=count_mismatch\n");
    fprintf(f, "histogram_old_length_new_is_old_plus_one:\n");
    for (i = 0; i < 65536; ++i) if (ct_ext_hist[i]) fprintf(f, "%u %u %llu\n", i, i + 1, ct_ext_hist[i]);
    fclose(f);
}
static void ct_checkpoint(void *pages) {
    if ((ct_hash & 16383ULL) == 0) {
        time_t now = time(NULL);
        if (now >= ct_last + 5) { ct_last = now; ct_snapshot(pages); ct_dump(); }
    }
}
static void ct_end_lookup(unsigned long long steps, int hit) {
    ct_lookup_steps += steps;
    if (steps > ct_lookup_max) ct_lookup_max = steps;
    if (hit) ++ct_hit; else ++ct_miss;
}
static void ct_at_exit(void) { ct_atexit_observed = 1; ct_dump(); }
#define main ct_real_main
'''.replace("REPORT_PATH", json.dumps(str(report)))

sig_extend = "static int l_Operations_list_to_int_extend_422dc36b18fec05b(OperationList * list)"
next_extend = "static int l_Operations_arena_signs_count_text_uses_p_1d6c8e6acd41b363(KernelArena * arena, ExpressionSign * signs, size_t * count, char * text, int uses, int priority, int rightward, int threshold)"
def extend(s):
    s = once(s, "    size_t count = path->length;\n", "    size_t count = path->length;\n    ++ct_ext; ct_ext_requested += count;\n    if (count > ct_ext_max) ct_ext_max = count;\n    if (count < 65536) ++ct_ext_hist[count]; else ++ct_ext_over;\n")
    s = once(s, "    if (grown == 0) {\n    return -1;", "    if (grown == 0) {\n    ++ct_ext_alloc_fail;\n    return -1;")
    old = "    if (l_Graph_arena_source_source_index_destinat_ce0679abf0d6cde7(list->arena, path, 0U, grown, 0U, count) != 0) {\n    return -1;\n    }"
    return once(s, old, old.replace("    return -1;", "    ++ct_ext_copy_fail;\n    return -1;") + "\n    ++ct_ext_ok; ct_ext_copied += count;")
text = edit_function(text, sig_extend, next_extend, extend)

sig_index = "static KernelPages * l_Arena_arena_to_ref_KernelPages_index_c41afdfa86a3df37(KernelArena * arena)"
sig_enter = "static void l_Arena_pages_chunk_enter_da8573d3915f83b0(KernelPages * pages, KernelChunk * chunk)"
def index(s):
    s = once(s, "    (pages->count) = 0U;\n", "    (pages->count) = 0U;\n    int ct_old_rebuild = ct_in_rebuild; ct_in_rebuild = 1; ++ct_rebuilds;\n")
    return once(s, "    return pages;\n}", "    ct_in_rebuild = ct_old_rebuild;\n    return pages;\n}")
text = edit_function(text, sig_index, sig_enter, index)

next_enter = "static size_t l_Arena_head_to_size_t_pages_3adb80a8985476f5(KernelChunk * head)"
def enter(s):
    s = once(s, "{\n    uintptr_t start", "{\n    ++ct_enter;\n    uintptr_t start")
    pattern = r"    size_t slot = [^\n]+;\n"
    matches = list(re.finditer(pattern, s))
    if len(matches) != 1:
        raise ValueError(f"expected one insertion slot declaration, got {len(matches)}")
    at = matches[0].start()
    setup = "    unsigned int ct_kind = ct_in_rebuild ? 1 : 0;\n    unsigned long long ct_steps = 1;\n    double ct_load = (double)pages->count / ((double)pages->mask + 1.0);\n    ++ct_insert[ct_kind]; ct_insert_load_sum[ct_kind] += ct_load;\n    if (ct_load > ct_insert_load_max[ct_kind]) ct_insert_load_max[ct_kind] = ct_load;\n"
    s = s[:at] + setup + s[at:]
    s = once(s, "    while ((pages->keys[slot]) != 0U) {\n", "    while ((pages->keys[slot]) != 0U) {\n    ++ct_steps;\n    if (pages->keys[slot] == page) ++ct_insert_same[ct_kind]; else ++ct_insert_different[ct_kind];\n")
    return once(s, "    (pages->keys[slot]) = page;", "    ct_insert_steps[ct_kind] += ct_steps;\n    if (ct_steps > ct_insert_max[ct_kind]) ct_insert_max[ct_kind] = ct_steps;\n    (pages->keys[slot]) = page;")
text = edit_function(text, sig_enter, next_enter, enter)

sig_probe = "static KernelChunk * l_Arena_arena_address_count_to_ref_KernelC_c862120580512175(KernelArena * arena, unsigned char * address, size_t count)"
next_probe = "static KernelOwned * l_Arena_arena_address_to_ref_KernelOwned_r_7a084c6095769e79(KernelArena * arena, unsigned char * address)"
def probe(s):
    s = once(s, "{\n    if ((arena == 0) || (address == 0)) {\n    return 0;", "{\n    ++ct_lookup;\n    if ((arena == 0) || (address == 0)) {\n    ++ct_invalid;\n    return 0;")
    s = once(s, "    if (pages == 0) {\n    KernelChunk * walked", "    if (pages == 0) {\n    ++ct_fallback;\n    KernelChunk * walked")
    s = once(s, "    uintptr_t at = (((uintptr_t)address));", "    ct_checkpoint(pages);\n    ++ct_hash;\n    if ((ct_hash & 1023ULL) == 0) {\n        double load = (double)pages->count / ((double)pages->mask + 1.0);\n        ++ct_lookup_load_samples; ct_lookup_load_sum += load;\n        if (load > ct_lookup_load_max) ct_lookup_load_max = load;\n    }\n    unsigned long long ct_steps = 0;\n    uintptr_t at = (((uintptr_t)address));")
    s = once(s, "    while ((pages->keys[slot]) != 0U) {\n", "    while ((pages->keys[slot]) != 0U) {\n    ++ct_steps;\n")
    s = once(s, "    return chunk;", "    ct_end_lookup(ct_steps, 1);\n    return chunk;")
    s = once(s, "    }\n    }\n    slot = ((slot + 1U) & (pages->mask));", "    }\n    ++ct_lookup_same_range_miss;\n    } else {\n    ++ct_lookup_different;\n    }\n    slot = ((slot + 1U) & (pages->mask));")
    return once(s, "    return 0;\n}\n", "    ct_end_lookup(ct_steps + 1, 0);\n    return 0;\n}\n")
text = edit_function(text, sig_probe, next_probe, probe)

# Called at a checkpoint in the same thread, after the actual lookup has resolved
# its table. Its separate scratch map never modifies the measured table. This
# counts one table at one instant; it is not a census of all live arenas.
snapshot = r'''
struct ct_page_entry { uintptr_t key; size_t count; };
static void ct_snapshot(void *raw) {
    KernelPages *pages = (KernelPages *)raw;
    struct ct_page_entry *map;
    size_t capacity, slots, i;
    ct_snapshot_status = 2;
    ct_snap_capacity = ct_snap_entries = ct_snap_distinct = 0;
    ct_snap_sum = ct_snap_max = ct_snap_over16 = ct_snap_bytes = 0;
    if (!pages || !pages->keys || pages->mask == SIZE_MAX) return;
    capacity = pages->mask + 1;
    if (!capacity || (capacity & (capacity - 1)) || pages->count > capacity ||
        capacity > SIZE_MAX / (2 * sizeof(struct ct_page_entry))) return;
    slots = capacity * 2;
    ct_snap_capacity = capacity;
    ct_snap_entries = pages->count;
    ct_snap_bytes = slots * sizeof(struct ct_page_entry);
    map = (struct ct_page_entry *)calloc(slots, sizeof(struct ct_page_entry));
    if (!map) { ct_snapshot_status = 3; return; }
    for (i = 0; i < capacity; ++i) {
        uintptr_t key = pages->keys[i];
        size_t at;
        if (!key) continue;
        at = (size_t)((uint64_t)key * 11400714819323198485ULL) & (slots - 1);
        while (map[at].key && map[at].key != key) at = (at + 1) & (slots - 1);
        if (!map[at].key) { map[at].key = key; ++ct_snap_distinct; }
        ++map[at].count;
        ++ct_snap_sum;
    }
    for (i = 0; i < slots; ++i) if (map[i].key) {
        if (map[i].count > ct_snap_max) ct_snap_max = map[i].count;
        if (map[i].count > 16) ++ct_snap_over16;
    }
    free(map);
    ct_snapshot_status = ct_snap_sum == ct_snap_entries ? 1 : 4;
}
'''
text = once(text, sig_probe + "\n{", snapshot + "\n" + sig_probe + "\n{")

suffix = r'''
#undef main
int main(int argc, char **argv) { atexit(ct_at_exit); return ct_real_main(argc, argv); }
'''
with destination.open("x", encoding="utf-8", newline="\n") as f:
    f.write(prefix + "\n" + text + "\n" + suffix)
print(f"wrote isolated instrumented C: {destination}")
