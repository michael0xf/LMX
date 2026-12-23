#!/usr/bin/env python3
"""phases.py (helper, 23 December 2026): the self time of a sampled translation, by the phase of the kernel module that
defines each function's group. Reuses the sample format of sampler.c (four addresses: pc and three return addresses).

usage: phases.py BINARY SAMPLES KERNEL_DIR [TOP]

BINARY: the -g tool (lmx_g). SAMPLES: the sampler's file. KERNEL_DIR: the kernel's sources (kernel/*.lm2). The group of a
symbol is the CamelCase word before its first underscore (`l_Names_...` is Names); the group's file is the file whose top
group head `    Name:` (4 spaces) names it. The file's phase is the table PHASE below. A sample of a function in no group of the
kernel (libc, the loader, the TinyCC runtime) is `outside`. Output: the share of the samples by phase, then the top functions
of each phase. The phase of a file is a reading of its role; the table is the place to change it.
"""
import bisect
import collections
import glob
import os
import re
import struct
import subprocess
import sys

PHASE = {
    # reading the source files and the recipe
    "reader.lm2": "reading", "scan.lm2": "reading", "source_document.lm2": "reading", "syntax_graph.lm2": "reading",
    "parser_service.lm2": "reading", "recipe.lm2": "reading", "imprint.lm2": "reading", "static.lm2": "reading",
    # building the graph (the nodes, the operations, the places of the graph)
    "builder.lm2": "building", "graph.lm2": "building", "graph_part.lm2": "building", "graph_put.lm2": "building",
    "graph_tool.lm2": "building", "graph_transfer.lm2": "building", "operations.lm2": "building", "operand.lm2": "building",
    "square_parts.lm2": "building", "reparent.lm2": "building", "orphan.lm2": "building", "admission.lm2": "building",
    "layout.lm2": "building", "conversion_index.lm2": "building", "conversion_table.lm2": "building",
    # names and TYPEs (the name index, the TYPE rows, the numbers and the literals)
    "names.lm2": "names+TYPEs", "types.lm2": "names+TYPEs", "numbers.lm2": "names+TYPEs", "literal.lm2": "names+TYPEs",
    "fold.lm2": "names+TYPEs", "frame_types.lm2": "names+TYPEs", "arrays.lm2": "names+TYPEs",
    "array_commit.lm2": "names+TYPEs", "array_snapshot.lm2": "names+TYPEs",
    # the walk (what is reached from the program's entry, its places, its calls, its modifiers)
    "walk.lm2": "walk", "walk_text.lm2": "walk", "graph_walk.lm2": "walk", "calls.lm2": "walk",
    "modifiers.lm2": "walk", "callback.lm2": "walk", "square_parts.lm2": "walk", "unit_check.lm2": "walk",
    # writing the C and the text of the product
    "writer.lm2": "writing C+text", "printer.lm2": "writing C+text", "unit.lm2": "writing C+text",
    "unit_text.lm2": "writing C+text", "unit_declarations.lm2": "writing C+text", "lower_text.lm2": "writing C+text",
    "text.lm2": "writing C+text", "l1_cname.lm2": "writing C+text", "l1_emit_decl.lm2": "writing C+text",
    "l1_emit_expr.lm2": "writing C+text", "l1_emit_fn.lm2": "writing C+text", "l1_emit_header.lm2": "writing C+text",
    "l1_emit_stmt.lm2": "writing C+text", "l1_graph.lm2": "writing C+text", "l1_headers.lm2": "writing C+text",
    "l1_path.lm2": "writing C+text", "l1_platform.lm2": "writing C+text", "l1_receivers.lm2": "writing C+text",
    "l1_state.lm2": "writing C+text", "l1_text.lm2": "writing C+text", "l1_unit.lm2": "writing C+text",
    "translator.lm2": "writing C+text", "target.lm2": "writing C+text",
}
# the rest of the kernel's files are the support of every phase: memory, records, tables, arenas, threads, messages,
# ownership and the executor; they are counted as `support` and attributed to the phase that called them below.
SUPPORT = "support"
# the utilities that every phase calls (the names, the TYPEs, the text and the characters of a name, the printer's word
# tests, the records and the cell reads of the graph, the modifiers): with the utility view they take the phase of the
# nearest caller in the four frames of the sample (the view `caller`); the strict view counts them where they are defined.
UTILITY = {
    "names.lm2", "types.lm2", "text.lm2", "printer.lm2", "records.lm2", "record_words.lm2", "runtime_records.lm2",
    "tables.lm2", "memory.lm2", "arena.lm2", "sys.lm2", "numbers.lm2", "modifiers.lm2", "scan.lm2", "graph.lm2",
    "graph_put.lm2", "graph_tool.lm2", "operand.lm2", "admission.lm2",
}


def load_groups(kernel_dir):
    group_file = {}
    for path in glob.glob(os.path.join(kernel_dir, "*.lm2")):
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                m = re.match(r"^    ([A-Z][A-Za-z0-9]*):\s*$", line)
                if m:
                    group_file.setdefault(m.group(1), os.path.basename(path))
    return group_file


def load_symbols(binary):
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] in ("t", "T"):
            syms.append((int(parts[0], 16), parts[2]))
    return syms


def read_samples(path):
    with open(path, "rb") as f:
        data = f.read()
    count = len(data) // 32
    values = struct.unpack("<%dQ" % (4 * count), data[:32 * count])
    return [values[i:i + 4] for i in range(0, 4 * count, 4)]


def main():
    binary, samples, kernel_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    top = int(sys.argv[4]) if len(sys.argv) > 4 else 15
    syms = load_symbols(binary)
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]
    group_file = load_groups(kernel_dir)

    def symbol(pc):
        if pc == 0:
            return None
        if pc < lo or pc > hi:
            return None
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    def phase_of(name):
        if name is None:
            return None, "outside"
        m = re.match(r"^l_([A-Z][A-Za-z0-9]*)_", name)
        if not m:
            return None, "outside"
        fname = group_file.get(m.group(1))
        if fname is None:
            return None, "outside"
        return PHASE.get(fname, SUPPORT), fname

    mode = os.environ.get("PHASE_VIEW", "strict")
    rows = read_samples(samples)
    total = len(rows)
    by_phase = collections.Counter()
    by_fn = collections.defaultdict(collections.Counter)
    for pc, c1, c2, c3 in rows:
        chain = [symbol(x) for x in (pc, c1, c2, c3)]
        phase, fname = None, None
        for name in chain:
            ph, fn = phase_of(name)
            if fn == "outside":
                continue
            if fname is None:
                fname = fn
            if mode == "caller" and fn in UTILITY:
                continue
            if ph is not None and ph != SUPPORT:
                phase = ph
                break
        if phase is None:
            if fname is None:
                phase = "outside"
            elif mode == "caller" and fname in UTILITY:
                phase = "utility, no phase in four frames"
            else:
                phase = SUPPORT
        by_phase[phase] += 1
        by_fn[phase][chain[0] if chain[0] else "none"] += 1
    print("samples: %d (every share below is of these samples)" % total)
    print("rank  share  samples  phase")
    for i, (ph, n) in enumerate(by_phase.most_common(), 1):
        print("%4d %6.2f%% %8d  %s" % (i, 100.0 * n / total, n, ph))
    for ph, _ in by_phase.most_common():
        print("--- top functions of %s (self, by the sample's pc):" % ph)
        for name, n in by_fn[ph].most_common(min(top, 6)):
            print("   %6.2f%%  %5d  %s" % (100.0 * n / total, n, name))


if __name__ == "__main__":
    main()
