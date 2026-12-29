# bytes_probe.py (helper, 29 December 2026; opus's step 0 for sonnet): the bytes that ONE continued append of the text "x :int 1" takes in the owner arena.
# It runs at the stop lmx.c:15099 of the 233 tool at its start (the program's remainder append, stub.lm2 program_to_ref_lmx read). There: the sum of `used`
# over all chunks of the owner arena (ordinary chain from `first`, sealed chain from `eternal_first`), then ONE call of the continued variant
# (l_Builder_arena_root_bytes_count_refusal_c_64b144d32f173a20: it goes to direct or apart by the arena's waiting_lost), with the 8 bytes of the text,
# then the sum again. The difference is the bytes of the appended text.
import gdb

FN = "l_Builder_arena_root_bytes_count_refusal_c_64b144d32f173a20"
TEXT = b"x :int 1"


def used_sum(arena):
    total = 0
    chunks = 0
    for head in ("first", "eternal_first"):
        c = arena.dereference()[head]
        steps = 0
        while int(c) != 0:
            cell = c.dereference()
            total += int(cell["used"])
            chunks += 1
            c = cell["next"]
            steps += 1
            if steps > 10000000:
                raise RuntimeError("the chain of chunks does not end: " + head)
    return total, chunks


def probe():
    arena = gdb.parse_and_eval("arena")
    root = gdb.parse_and_eval("root")
    before, chunks_before = used_sum(arena)
    inf = gdb.selected_inferior()
    buf = int(gdb.parse_and_eval("(void *) malloc(64)"))
    hold = int(gdb.parse_and_eval("(void *) malloc(64)"))
    inf.write_memory(buf, TEXT)
    inf.write_memory(hold, b"\x00" * 64)
    rc = int(gdb.parse_and_eval("%s((void *) %d, (void *) %d, (void *) %d, %d, (void *) %d, (void *) %d)"
                                % (FN, int(arena), int(root), buf, len(TEXT), hold, hold + 16)))
    after, chunks_after = used_sum(arena)
    print("BYTES rc=%d text=%d before=%d after=%d delta=%d chunks=%d->%d"
          % (rc, len(TEXT), before, after, after - before, chunks_before, chunks_after))
