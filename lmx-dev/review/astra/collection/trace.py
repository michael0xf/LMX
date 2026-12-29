"""Instrument only a temporary translation. Compare the ordered mutable chains at sweep."""
from pathlib import Path
from collections import Counter
import sys


def prepare():
    text = "#include <stdio.h>\nstatic _Thread_local size_t questions, sender;\n" + Path("lmx.c").read_text()
    for name, code in [
        ("l_Arena_arena_address_count_to_ref_KernelC_c862120580512175", "++questions;"),
        ("l_Probe_Probe_turn_", "sender = 1;"),
        ("l_Collection_arena_thread_collect_", "questions = 0;"),
    ]:
        marker = "/*@ definition " + name
        assert text.count(marker) == 1, name
        insert = text.index("\n{\n", text.index(marker)) + 3
        text = text[:insert] + code + "\n" + text[insert:]
    a = text.index("/*@ definition l_Collection_arena_thread_state_finish_")
    b = text.index("/*@ definition ", a + 1)
    s = text[a:b]
    init = s.index("    while (chunk != 0)")
    kept = s.index("\n", s.index("    if (l_Collection_set_value_contains_", init)) + 1
    given = s.index("    l_Arena_chunk_bytes_capacity_give_", kept)
    end = s.rindex("    return 0;")
    def record(sign):
        return f'''    if (n < 0 || n > sizeof(row) - 160) abort();
    n += snprintf(row+n, sizeof(row)-n, " {sign}%zu/%zu/%zu/%d",
                  chunk->used, chunk->capacity, chunk->owned, chunk->sealed);
'''
    s = (s[:init] + '''    char row[32768];
    int n = snprintf(row, sizeof(row), "%zu %zu %zu %zu %zu", questions, sender,
                     arena->collections, queue->count, chunks->count);
''' + s[init:kept] + record("+") + s[kept:given] + record("-") + s[given:end] +
         '    fprintf(stderr, "gc %s\\n", row);\n' + s[end:])
    Path("trace.c").write_text(text[:a] + s + text[b:])


def inspect(path):
    rows = Counter()
    questions = released = capacity = 0
    for line in Path(path).read_text().splitlines():
        if not line.startswith("gc "):
            raise ValueError(line)
        _, asks, sender, turn, queue, kept, *chain = line.split()
        assert int(kept) == sum(v[0] == "+" for v in chain)
        rows[sender, turn, queue, *chain] += 1
        questions += int(asks)
        for entry in chain:
            if entry.startswith("-"):
                released += 1
                capacity += int(entry.split("/")[1])
    print(path, "sweeps", rows.total(), "released", released, "bytes", capacity, "probes", questions)
    if rows.total() != 400:
        sys.exit("Incomparable schedules: expected 200 sweeps in each actor. See the reported counts.")
    assert released > 0
    assert {(int(r[0]), int(r[1])) for r in rows} == {(role, n) for role in (0, 1) for n in range(1, 201)}
    return rows


if len(sys.argv) == 1:
    prepare()
else:
    a, b = map(inspect, sys.argv[1:])
    if a != b:
        sys.exit(f"different sweeps: {next(iter(a-b), None)} vs {next(iter(b-a), None)}")
    print("Same decisions in every chain")
