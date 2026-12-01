"""Prepare an INSTRUMENTED copy of the K3n part 2 kernel (counters of the candidate loops; never in the repository
tree) in the layout of a mutant stage, so that k3n2_mutant.sh builds its runtime: `bash k3n2_mutant.sh X1`.

    python k3n2_instr.py prepare X1

The counters live in a C header k3n_counters.h written into both source trees (static per translation unit, reported
at process exit by a destructor):
  range module     c0 calls of lmx_range_add_view, c1 entries shifted by its insertions, c2 probes of the bisection
                   (lmx_range_entry_at), c3 calls of the bisection
  graph_run module c4 rows of names passed by lmx_graph_copy_metadata, t4..t7 clock ticks of the phases of the tail
                   (items, places, puts, reception), t8 the whole tail, c8 calls of the tail
  graph module     c9 words scanned by lmx_graph_name_address, c10 its calls
  arena module     c11 pools walked by lmx_arena_find_profiled
The repository's working tree is only read.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
CAND = CF / "coder-k3n2-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
SRC = "selfbuild/src/l2src/"

HEADER = r'''#ifndef K3N_COUNTERS_H
#define K3N_COUNTERS_H
#include <stdio.h>
#include <time.h>
static size_t k3n_c[32];
static unsigned long k3n_t[32];
static clock_t k3n_mark[32];
static void k3n_add(int i, size_t n) { k3n_c[i] += n; }
static void k3n_tic(int i) { k3n_mark[i] = clock(); }
static void k3n_toc(int i) { k3n_t[i] += (unsigned long) (clock() - k3n_mark[i]); }
__attribute__((destructor)) static void k3n_report(void) {
    int i;
    fprintf(stderr, "K3N-COUNTERS");
    for (i = 0; i < 32; i++) {
        if (k3n_c[i]) fprintf(stderr, " c%d=%lu", i, (unsigned long) k3n_c[i]);
        if (k3n_t[i]) fprintf(stderr, " t%d=%lu", i, k3n_t[i]);
    }
    fprintf(stderr, "\n");
}
#endif
'''

RANGE = SRC + "lmx_range.lm2"
RUN = SRC + "lmx_graph_run.lm2"
GRAPH = SRC + "lmx_graph.lm2"
ARENA = SRC + "lmx_arena.lm2"
EDITS = [
    (RANGE,
     'include: "<stdlib.h>" "<stddef.h>" "<limits.h>"\n',
     'include: "<stdlib.h>" "<stddef.h>" "<limits.h>"\ninclude: "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/k3n-hdrs/k3n_counters.h"\n'),
    (RANGE,
     "    size_t: mid 0U\n    if: arena = 0 || owner = 0\n",
     "    size_t: mid 0U\n    size_t: shift 0U\n    if: arena = 0 || owner = 0\n"),
    (RANGE,
     "    at := low\n    # Re-importing the exact same physical range is a no-op.",
     "    at := low\n    shift := c.lmx_arena_index_len(arena) - at\n"
     "    c.k3n_add(0, 1U)\n    c.k3n_add(1, shift)\n"
     "    # Re-importing the exact same physical range is a no-op."),
    (RANGE,
     "    high := c.lmx_arena_index_len(arena)\n    while: low < high\n        mid := low + (high - low) / 2U\n"
     "        entry := c.lmx_arena_index_data(arena) + mid\n        if: p < entry\\lo\n",
     "    high := c.lmx_arena_index_len(arena)\n    c.k3n_add(3, 1U)\n    while: low < high\n"
     "        c.k3n_add(2, 1U)\n        mid := low + (high - low) / 2U\n"
     "        entry := c.lmx_arena_index_data(arena) + mid\n        if: p < entry\\lo\n"),
    # The write barrier: calls, steps of the walk to the chunk of an entry (with its clock), visited entries.
    (RANGE,
     "    last := first + bytes\n    high := c.lmx_arena_index_len(arena)\n",
     "    c.k3n_add(12, 1U)\n    last := first + bytes\n    high := c.lmx_arena_index_len(arena)\n"),
    (RANGE,
     "            if: array\\stride = 0U\n                return: 1\n"
     "            chunk := array\\head\n"
     "            while: chunk != 0 && (cast: (@) c.lmx_chunk_data(chunk)) != entry\\lo\n"
     "                chunk := chunk\\next\n",
     "            if: array\\stride = 0U\n                return: 1\n"
     "            chunk := array\\head\n"
     "            c.k3n_tic(13)\n"
     "            while: chunk != 0 && (cast: (@) c.lmx_chunk_data(chunk)) != entry\\lo\n"
     "                c.k3n_add(13, 1U)\n"
     "                chunk := chunk\\next\n"
     "            ---\n"
     "            c.k3n_toc(13)\n"),
    (RANGE,
     "        if: lo >= last\n            break\n",
     "        c.k3n_add(14, 1U)\n        if: lo >= last\n            break\n"),
    (RUN,
     'include: "<string.h>"\n',
     'include: "<string.h>"\ninclude: "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/k3n-hdrs/k3n_counters.h"\n'),
    (RUN,
     "    i := 0U\n    while: i < name_count\n        # name_address may grow/reallocate the table; keep only copied fields.\n",
     "    i := 0U\n    c.k3n_add(4, name_count)\n    while: i < name_count\n"
     "        # name_address may grow/reallocate the table; keep only copied fields.\n"),
    (RUN,
     "        c.lmx_walk_value_clear(@ value)\n"
     "        status := lmx_graph_eval_record(g, code, c.lmx_graph_get_in(g, statement, i), @ value)\n"
     "        if: status = 0\n"
     "            status := lmx_graph_tail_place(g, described, i, @ value, @ place)\n"
     "        ---\n"
     "        if: status = 0 && c.lmx_graph_put_in(g, made, i, place) != 0\n"
     "            status := 4\n",
     "        c.lmx_walk_value_clear(@ value)\n"
     "        c.k3n_tic(4)\n"
     "        status := lmx_graph_eval_record(g, code, c.lmx_graph_get_in(g, statement, i), @ value)\n"
     "        c.k3n_toc(4)\n"
     "        if: status = 0\n"
     "            c.k3n_tic(5)\n"
     "            status := lmx_graph_tail_place(g, described, i, @ value, @ place)\n"
     "            c.k3n_toc(5)\n"
     "        ---\n"
     "        c.k3n_tic(6)\n"
     "        if: status = 0 && c.lmx_graph_put_in(g, made, i, place) != 0\n"
     "            status := 4\n"
     "        c.k3n_toc(6)\n"),
    (RUN,
     "    if: c.lmx_walk_value_cell(g\\arena, made, out) != c.LMX_WALK_OK\n"
     "        return: 4\n"
     "    return: lmx_graph_result_receive(g, code, out)\n"
     "end: lmx_graph_return_tail\n",
     "    if: c.lmx_walk_value_cell(g\\arena, made, out) != c.LMX_WALK_OK\n"
     "        return: 4\n"
     "    c.k3n_tic(7)\n"
     "    status := lmx_graph_result_receive(g, code, out)\n"
     "    c.k3n_toc(7)\n"
     "    return: status\n"
     "end: lmx_graph_return_tail\n"),
    (RUN,
     "    described := lmx_graph_result_description(g, code)\n"
     "    if: described = 0 || n != c.lmx_graph_count(described)\n",
     "    c.k3n_add(8, 1U)\n"
     "    described := lmx_graph_result_description(g, code)\n"
     "    if: described = 0 || n != c.lmx_graph_count(described)\n"),
    (GRAPH,
     'include: "<float.h>"\n',
     'include: "<float.h>"\ninclude: "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/k3n-hdrs/k3n_counters.h"\n'),
    (GRAPH,
     "    if: i = state\\count\n        return: 1\n    i := lmx_graph_name_row(g, address)\n",
     "    c.k3n_add(10, 1U)\n    c.k3n_add(9, i)\n"
     "    if: i = state\\count\n        return: 1\n    i := lmx_graph_name_row(g, address)\n"),
    (ARENA,
     'include: "<string.h>"\n',
     'include: "<string.h>"\ninclude: "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/k3n-hdrs/k3n_counters.h"\n'),
    (ARENA,
     "    pool := (cast: (LmxPool@) arena\\arrays)\n"
     "    while: pool != 0\n"
     "        if: pool\\scalar_abi != 0\n"
     "            pool := pool\\next\n"
     "            continue\n"
     "        if: pool\\kind = kind && pool\\type = type && pool\\profile = pool_profile && pool\\role = c.LMX_POOL_ROLE_PLAIN\n",
     "    pool := (cast: (LmxPool@) arena\\arrays)\n"
     "    while: pool != 0\n"
     "        c.k3n_add(11, 1U)\n"
     "        if: pool\\scalar_abi != 0\n"
     "            pool := pool\\next\n"
     "            continue\n"
     "        if: pool\\kind = kind && pool\\type = type && pool\\profile = pool_profile && pool\\role = c.LMX_POOL_ROLE_PLAIN\n"),
]


def apply(root, edits, staged=False):
    for rel, old, new in edits:
        path = root / (rel.replace("selfbuild/", "", 1) if staged else rel)
        text = path.read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("anchor found %d times in %s:\n%s" % (text.count(old), path, old[:120]))
        path.write_bytes(text.replace(old, new).encode("utf-8"))
    # One copy for every translation unit: the generated C of a module and the amalgamated driver.c are compiled in
    # other directories, so the include is written with its absolute path.
    (CF / "k3n-hdrs").mkdir(exist_ok=True)
    (CF / "k3n-hdrs" / "k3n_counters.h").write_bytes(HEADER.encode("utf-8"))


def main():
    name = sys.argv[2]
    r2 = TMP / ("k3n2-mutant-%s" % name) / "repo"
    s2 = CF / ("coder-k3n2-mutant-%s" % name.lower())
    if s2.exists():
        raise SystemExit("the stage exists: " + str(s2))
    if r2.parent.exists():
        shutil.rmtree(r2.parent)
    r2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", r2 / "selfbuild")
    shutil.copytree(CAND, s2)
    apply(r2, EDITS)
    apply(s2, EDITS, staged=True)
    for rel in (RANGE, RUN, GRAPH, ARENA):
        print("%s  repo %s  instrumented %s" % (rel, hashlib.sha256((REPO / rel).read_bytes()).hexdigest()[:16],
                                                hashlib.sha256((r2 / rel).read_bytes()).hexdigest()[:16]))
    print("R2", r2)
    print("S2", s2)


if __name__ == "__main__":
    if sys.argv[1] == "prepare":
        main()
    else:
        raise SystemExit("prepare X1 only")
