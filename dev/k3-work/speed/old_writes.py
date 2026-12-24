# Instruments the C of a product so that, between the collections of the main thread's arena, every write into memory that
# was already there at the last collection is recorded: how many, how many of them put there the address of something newer
# (what «a run over what is new» would have to see), and which function wrote. Linux x86-64, TinyCC.
#   python3 -I old_writes.py IN_C OUT_C ; build OUT_C with -g ; run it, the report goes to stderr as `ow ...` lines ;
#   python3 -I old_writes.py --names BINARY REPORT
import bisect, re, subprocess, sys

HEAD = r"""#define _GNU_SOURCE
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#include <ucontext.h>
"""

BODY = r"""
/* old_writes */
#define OW_ROOM 4096
static struct { uintptr_t low, high; } ow_old[OW_ROOM];          /* protected pages */
static struct { uintptr_t bytes, used, end; } ow_chunk[OW_ROOM];  /* the mutable chunks as they stood */
static int ow_pages, ow_chunks, ow_on;
static uintptr_t ow_at, ow_rip, ow_open;
static long ow_turns, ow_writes, ow_newer, ow_seen_bytes, ow_used_bytes;
static struct { uintptr_t rip; long writes, newer; } ow_by[8192];

static int ow_newer_address(uintptr_t v) {
    int i;
    KernelChunk *c;
    for (i = 0; i < ow_chunks; i++)
        if (v >= ow_chunk[i].bytes && v < ow_chunk[i].end) return v >= ow_chunk[i].used;
    for (c = ow_arena_seen->first; c != 0; c = c->next)
        if (v >= (uintptr_t) c->bytes && v < (uintptr_t) c->bytes + c->capacity) return 1;
    return 0;
}

static void ow_fault(int n, siginfo_t *info, void *context) {
    ucontext_t *u = (ucontext_t *) context;
    uintptr_t a = (uintptr_t) info->si_addr;
    int i;
    for (i = 0; i < ow_pages; i++)
        if (a >= ow_old[i].low && a < ow_old[i].high) {
            ow_open = a & ~(uintptr_t) 4095;
            mprotect((void *) ow_open, 4096, PROT_READ | PROT_WRITE);
            ow_at = a;
            ow_rip = (uintptr_t) u->uc_mcontext.gregs[REG_RIP];
            u->uc_mcontext.gregs[REG_EFL] |= 0x100;
            return;
        }
    signal(SIGSEGV, SIG_DFL);
}

static void ow_step(int n, siginfo_t *info, void *context) {
    ucontext_t *u = (ucontext_t *) context;
    uintptr_t v = *(uintptr_t *) (ow_at & ~(uintptr_t) 7);
    unsigned h = (unsigned) (ow_rip * 2654435761u) % 8192;
    int newer = ow_newer_address(v), tries;
    for (tries = 0; tries < 8192 && ow_by[h].rip != 0 && ow_by[h].rip != ow_rip; tries++) h = (h + 1) % 8192;
    ow_by[h].rip = ow_rip;
    ow_by[h].writes++;
    ow_by[h].newer += newer;
    ow_writes++;
    ow_newer += newer;
    u->uc_mcontext.gregs[REG_EFL] &= ~0x100;
    if (ow_on) mprotect((void *) ow_open, 4096, PROT_READ);
}

static void ow_report(void) {
    int h;
    fprintf(stderr, "ow turns %ld writes %ld newer %ld\n", ow_turns, ow_writes, ow_newer);
    fprintf(stderr, "ow protected %ld of %ld used bytes, on average\n", ow_seen_bytes / (ow_turns ? ow_turns : 1), ow_used_bytes / (ow_turns ? ow_turns : 1));
    for (h = 0; h < 8192; h++)
        if (ow_by[h].rip != 0) fprintf(stderr, "ow at %lx %ld %ld\n", (unsigned long) ow_by[h].rip, ow_by[h].writes, ow_by[h].newer);
}

static void ow_open_all(void) {
    int i;
    ow_on = 0;
    for (i = 0; i < ow_pages; i++) mprotect((void *) ow_old[i].low, ow_old[i].high - ow_old[i].low, PROT_READ | PROT_WRITE);
    ow_pages = 0;
}

static void ow_close(KernelArena *arena) {
    KernelChunk *c;
    ow_chunks = 0;
    for (c = arena->first; c != 0 && ow_chunks < OW_ROOM; c = c->next) {
        uintptr_t low = ((uintptr_t) c->bytes + 4095) & ~(uintptr_t) 4095, high = ((uintptr_t) c->bytes + c->used) & ~(uintptr_t) 4095;
        ow_chunk[ow_chunks].bytes = (uintptr_t) c->bytes;
        ow_chunk[ow_chunks].used = (uintptr_t) c->bytes + c->used;
        ow_chunk[ow_chunks].end = (uintptr_t) c->bytes + c->capacity;
        ow_chunks++;
        ow_used_bytes += c->used;
        if (high > low) {
            ow_seen_bytes += high - low;
            ow_old[ow_pages].low = low;
            ow_old[ow_pages].high = high;
            ow_pages++;
        }
    }
    ow_on = 1;
    for (int i = 0; i < ow_pages; i++) mprotect((void *) ow_old[i].low, ow_old[i].high - ow_old[i].low, PROT_READ);
    /* OW_POKE: the positive control, one write of a newer address into an old word at each collection, the word put back after */
    if (ow_pages != 0 && getenv("OW_POKE") != 0) {
        volatile uintptr_t *word = (volatile uintptr_t *) ow_old[0].low;
        uintptr_t was = *word;
        int at = 0;
        while (at < ow_chunks - 1 && ow_chunk[at].used + 16 > ow_chunk[at].end) at++;
        *word = ow_chunk[at].used + 8;
        *word = was;
    }
}
"""

WRAP = r"""
static int NAME(KernelArena * arena, KernelLmx * thread)
{
    static KernelArena *first;
    static int set;
    int answer, mine = syscall(SYS_gettid) == getpid();
    if (mine && !set) {
        struct sigaction a = {0};
        a.sa_flags = SA_SIGINFO;
        a.sa_sigaction = ow_fault;
        sigaction(SIGSEGV, &a, 0);
        a.sa_sigaction = ow_step;
        sigaction(SIGTRAP, &a, 0);
        atexit(ow_report);
        set = 1;
        first = arena;
    }
    mine = mine && arena == first;
    if (mine) { ow_open_all(); ow_turns++; }
    answer = NAME_inner(arena, thread);
    if (mine) { ow_arena_seen = arena; ow_close(arena); }
    return answer;
}
"""


def names(binary, report):
    table = []
    for line in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] in "tTwW":
            table.append((int(parts[0], 16), re.sub(r"_[0-9a-f]{16}$", "", parts[2])))
    starts = [a for a, _ in table]
    by = {}
    for line in open(report):
        f = line.split()
        if f[:2] == ["ow", "turns"]:
            turns, writes, newer = int(f[2]), int(f[4]), int(f[6])
        elif f[:2] == ["ow", "at"]:
            at = int(f[2], 16)
            i = bisect.bisect_right(starts, at) - 1
            name = table[i][1] if i >= 0 and at < starts[-1] + 65536 else "(a library)"
            w, n = by.get(name, (0, 0))
            by[name] = (w + int(f[3]), n + int(f[4]))
    for line in open(report):
        if line.startswith("ow protected"):
            print(line.strip()[3:])
    print(f"collections {turns}: writes into old memory {writes} ({writes / turns:.1f} a turn), of them an address of something newer {newer} ({newer / turns:.1f} a turn)")
    for name, (w, n) in sorted(by.items(), key=lambda p: (-p[1][1], -p[1][0]))[:25]:
        print(f"{n:8d} newer {w:8d} writes  {name}")


if sys.argv[1] == "--names":
    names(sys.argv[2], sys.argv[3])
    sys.exit()

src = open(sys.argv[1]).read()
found = re.search(r"^static int (l_Collection_arena_thread_collect_[0-9a-f]+)\(KernelArena \* arena, KernelLmx \* thread\)\n\{", src, re.M)
assert found, "no definition of the collection"
name = found[1]
src = src[:found.start()] + "static KernelArena *ow_arena_seen;" + BODY + "\nstatic int " + name + "_inner(KernelArena * arena, KernelLmx * thread)\n{" + src[found.end():]
src = HEAD + src + WRAP.replace("NAME", name)
open(sys.argv[2], "w").write(src)
