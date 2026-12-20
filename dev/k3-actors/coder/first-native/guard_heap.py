"""A probe, not a gate: A GUARDED HEAP for a C program that corrupts its heap and has no debugger (generation 2 died in malloc:
«corrupted top size»). malloc, calloc, realloc and free are DEFINED in a copy of the C, before everything else: every block ends where a
page ends, a page that none may read or write follows, so that a write past the end of any block stops the program AT THE INSTRUCTION
that writes; a handler of SIGSEGV and SIGBUS says the address and the instruction, and the number of allocations made before. The
function that holds the instruction is then read from the symbols of the binary (guard_heap.sh).

Usage: python guard_heap.py <the C> <the copy to write>
"""
from __future__ import annotations

from pathlib import Path
import sys

GUARD = r"""
/* THE GUARDED HEAP (a probe): every block ends where a page ends, and a page that none may touch follows it */
#include <sys/mman.h>
#include <signal.h>
#include <ucontext.h>
#define LM_GUARD_SLOTS 262144
static struct { unsigned char * map; size_t size; } lm_blocks[LM_GUARD_SLOTS];
static size_t lm_allocations = 0;
static size_t lm_slot_of(void * block)
{
    size_t at;
    for (at = 0; at < LM_GUARD_SLOTS; at++)
        if (lm_blocks[at].map != 0 && (unsigned char *)block >= lm_blocks[at].map && (unsigned char *)block < lm_blocks[at].map + lm_blocks[at].size)
            return at + 1U;
    return 0U;
}
static void * lm_guard_alloc(size_t size)
{
    size_t at;
    size_t page = 4096U;
    size_t room = (size + 15U) & ~(size_t)15U;
    unsigned char * map;
    if (size == 0U)
        room = 16U;
    while (room > page)
        page += 4096U;
    for (at = 0; at < LM_GUARD_SLOTS && lm_blocks[at].map != 0; at++)
        ;
    if (at == LM_GUARD_SLOTS) {
        fputs("GUARD: no slot for a block\n", stderr);
        _exit(72);
    }
    map = mmap(0, page + 4096U, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (map == MAP_FAILED)
        return 0;
    if (mprotect(map + page, 4096U, PROT_NONE) != 0) {
        munmap(map, page + 4096U);
        return 0;
    }
    lm_blocks[at].map = map;
    lm_blocks[at].size = page + 4096U;
    lm_allocations++;
    return map + page - room;
}
void * malloc(size_t size)
{
    return lm_guard_alloc(size);
}
void * calloc(size_t count, size_t size)
{
    return lm_guard_alloc(count * size);
}
void * realloc(void * old, size_t size)
{
    size_t at;
    void * made;
    if (old == 0)
        return lm_guard_alloc(size);
    at = lm_slot_of(old);
    made = lm_guard_alloc(size);
    if (made == 0)
        return 0;
    if (at != 0U) {
        size_t page = lm_blocks[at - 1U].size - 4096U;
        size_t room = page - ((size_t)old - (size_t)lm_blocks[at - 1U].map);
        memcpy(made, old, room < size ? room : size);
    }
    free(old);
    return made;
}
void free(void * block)
{
    size_t at;
    if (block == 0)
        return;
    at = lm_slot_of(block);
    if (at == 0U) {
        fputs("GUARD: a free of a block that is not ours\n", stderr);
        _exit(73);
    }
    munmap(lm_blocks[at - 1U].map, lm_blocks[at - 1U].size);
    lm_blocks[at - 1U].map = 0;
}
static void lm_guard_fault(int signal_number, siginfo_t * info, void * context)
{
    char said[200];
    ucontext_t * machine = (ucontext_t *)context;
    int length = snprintf(said, sizeof(said), "GUARD: a write into a guarded page at address %p, from instruction %p, after %zu allocations\n",
                          info->si_addr, (void *)machine->uc_mcontext.gregs[REG_RIP], lm_allocations);
    (void)signal_number;
    fwrite(said, 1, length, stderr);
    /* the words on the stack at the fault: among them the places the callers return to */
    {
        void ** stack = (void **)machine->uc_mcontext.gregs[REG_RSP];
        int at;
        for (at = 0; at < 8; at++) {
            length = snprintf(said, sizeof(said), "GUARD: stack %d: %p\n", at, stack[at]);
            fwrite(said, 1, length, stderr);
        }
    }
    fflush(stderr);
    _exit(74);
}
static void lm_guard_install(void)
{
    struct sigaction action;
    memset(&action, 0, sizeof(action));
    action.sa_sigaction = lm_guard_fault;
    action.sa_flags = SA_SIGINFO;
    sigaction(SIGSEGV, &action, 0);
    sigaction(SIGBUS, &action, 0);
}
"""


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    source, out = Path(sys.argv[1]), Path(sys.argv[2])
    lines = source.read_text(encoding="utf-8").split("\n")
    # the functions of the text, in its order: the binary of TinyCC carries no table of symbols, so the guarded copy says the
    # address of every function at the start (WHERE <address> <name>), and the place of the fault is read from those lines
    import re
    definition = re.compile(r"^(?:static )?(?:[A-Za-z_][A-Za-z_0-9]*[ *]+)+([A-Za-z_][A-Za-z_0-9]*)\([^;]*$")
    names = []
    for at, line in enumerate(lines):
        found = definition.match(line)
        if found and at + 1 < len(lines) and lines[at + 1] == "{" and found.group(1) not in ("malloc", "calloc", "realloc", "free", "main", "lm_guard_alloc", "lm_guard_fault", "lm_guard_install", "lm_slot_of"):
            names.append(found.group(1))
    where = ["static void lm_guard_where(void)", "{"] + ['    fprintf(stderr, "WHERE %%p %%s\\n", (void *)%s, "%s");' % (name, name) for name in names] + ["    fflush(stderr);", "}", ""]
    main_at = next(at for at, line in enumerate(lines) if line.startswith("int main("))
    opening = next(at for at in range(main_at, len(lines)) if lines[at] == "{")
    lines[opening + 1:opening + 1] = ["    lm_guard_install();", "    lm_guard_where();"]
    lines[main_at:main_at] = GUARD.split("\n") + where
    lines.insert(0, "#define _GNU_SOURCE 1")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("the guarded copy written to %s (%d lines)" % (out, len(lines)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
