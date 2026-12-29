# refused_probe.py (helper, 29 December 2026; sonnet's question): what REMAINS in the owner arena after a REFUSED text. At the stop of the program's remainder
# append (the judge's patched tool), the judge's report (lm_report: unreached records, name rows, REST) and the sum of `used` over the owner's chunks are taken
# before ONE call of the continued variant with the text "(" (a syntax error: the Reader refuses it, the call returns 2), then the same after it. The
# owner's report is printed between the marks MARK before / MARK after; REFUSED gives rc and the byte sums. Read the tool's memory only through the call.
import gdb
import bytes_probe

FN = "l_Builder_arena_root_bytes_count_refusal_c_64b144d32f173a20"
TEXT = b"("


def mark(label):
    gdb.execute('call (int) printf("MARK %s\\n")' % label)
    gdb.execute("call (int) fflush(0)")


def report():
    gdb.execute("call (void) lm_report(arena, root)")
    gdb.execute("call (int) fflush(0)")


def probe():
    arena = gdb.parse_and_eval("arena")
    root = gdb.parse_and_eval("root")
    mark("before")
    report()
    before, chunks_before = bytes_probe.used_sum(arena)
    inf = gdb.selected_inferior()
    buf = int(gdb.parse_and_eval("(void *) malloc(64)"))
    hold = int(gdb.parse_and_eval("(void *) malloc(64)"))
    inf.write_memory(buf, TEXT)
    inf.write_memory(hold, b"\x00" * 64)
    rc = int(gdb.parse_and_eval("%s((void *) %d, (void *) %d, (void *) %d, %d, (void *) %d, (void *) %d)"
                                % (FN, int(arena), int(root), buf, len(TEXT), hold, hold + 16)))
    after, chunks_after = bytes_probe.used_sum(arena)
    mark("after")
    report()
    print("REFUSED rc=%d text=%d before=%d after=%d delta=%d chunks=%d->%d"
          % (rc, len(TEXT), before, after, after - before, chunks_before, chunks_after))
