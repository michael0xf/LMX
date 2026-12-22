
/* ===== lmx_probe (coder, 21 December 2026): what the binary reads of the graph of its program while R0 runs =====
   This text is appended to a COPY of the C of a product under /tmp/k3-coder-gate/tool (mk_probe.py), and main of the copy calls
   lmx_probe_freeze after Stub\start and lmx_probe_report before Stub\finish. Between the two, every whole page of the chunks that the
   arena of the program and its canonical arena took before R0 is PROT_NONE. An access to such a page is a fault: the handler notes
   its address, its reader and its direction, opens the page and lets ONE instruction run (the trap flag of the thread); the trap
   closes the page again. So every access is seen. A touch is written once for an address and a reader together, with its count.
   A word of the probe set between dots in upper case (the word PROBE, a dot, the name of a method of the kernel with dots for its
   separators) is replaced by mk_probe.py with the name the walk gave that method. */
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#ifndef REG_RIP
#define REG_RIP 16
#endif
#ifndef REG_EFL
#define REG_EFL 17
#endif
#ifndef REG_ERR
#define REG_ERR 19
#endif

#define PROBE_PAGE 4096UL
#define PROBE_LOG_ROOM 4194304UL
#define PROBE_TABLE_ENTRIES 8388608UL

struct probe_touch {
    uintptr_t address;
    uintptr_t reader;
    unsigned long count;
    unsigned char write;      /* 1 where an access was a write */
    unsigned char arena;      /* 1 the arena of the program, 2 its canonical arena */
    unsigned short thread;    /* the number of the OS thread in the system */
};

static struct probe_touch * probe_touches;   /* [PROBE_LOG_ROOM] */
static uint32_t * probe_table;               /* [PROBE_TABLE_ENTRIES]: the number and one of a touch, 0 where empty */
static uintptr_t * probe_pages;              /* the pages closed while R0 runs, ascending */
static unsigned char * probe_tags;           /* the arena of each page */
static size_t probe_page_count, probe_page_room;
static unsigned long probe_touch_count, probe_lost, probe_failures;
static unsigned long probe_covered[3], probe_uncovered[3], probe_pages_of[3], probe_free[3];
static int probe_frozen, probe_exact = 1, probe_switched, probe_stepped;
static unsigned long probe_step_limit;      /* LMX_PROBE_STEPS: after so many steps the mode of pages; 0: no bound */
static KernelArena * probe_arena, * probe_canonical;
static KernelLmx * probe_thread;
static FILE * probe_out;

/* the one addition of libatomic for a place of eight bytes (the kernel's C asks the library for its places the same way) */
unsigned long __atomic_fetch_add_8(void * place, unsigned long value, int order);

/* what a thread opened for the one instruction of a step; the place of a thread is taken by the low bits of its number in the
   system (TinyCC's C of the kernel takes its thread-local places by a key of pthread: here no place of the language is asked) */
struct probe_opened {
    uintptr_t pages[4];
    unsigned char count;
};
static struct probe_opened probe_threads[64];

static struct probe_opened * probe_self(void)
{
    return probe_threads + ((unsigned int) syscall(SYS_gettid) & 63U);
}

static int probe_compare(const void * left, const void * right)
{
    uintptr_t a = *(const uintptr_t *) left, b = *(const uintptr_t *) right;
    return a < b ? -1 : a > b ? 1 : 0;
}

static size_t probe_page_slot(uintptr_t page)
{
    size_t low = 0, high = probe_page_count;
    while (low < high) {
        size_t middle = low + (high - low) / 2;
        if (probe_pages[middle] < page) {
            low = middle + 1;
        } else {
            high = middle;
        }
    }
    if (low < probe_page_count && probe_pages[low] == page) {
        return low;
    }
    return (size_t) -1;
}

static void probe_note(uintptr_t address, uintptr_t reader, unsigned char write, unsigned char arena)
{
    uintptr_t mixed = (address >> 3) * 0x9E3779B97F4A7C15UL;
    mixed ^= mixed >> 29;
    mixed ^= reader * 0xD6E8FEB86659FD93UL;
    size_t slot = (size_t) (mixed >> 20) & (PROBE_TABLE_ENTRIES - 1UL);
    unsigned int thread = (unsigned int) syscall(SYS_gettid);
    for (;;) {
        uint32_t held = probe_table[slot];
        if (held == 0) {
            break;
        }
        struct probe_touch * touch = probe_touches + (held - 1);
        if (touch->address == address && touch->reader == reader) {
            touch->count++;
            touch->write |= write;
            return;
        }
        slot = (slot + 1) & (PROBE_TABLE_ENTRIES - 1UL);
    }
    if (probe_touch_count == PROBE_LOG_ROOM) {
        /* the log is full: from here a page stays open after its first fault, and its later accesses are not seen */
        if (probe_exact) {
            probe_exact = 0;
            probe_switched = 1;
        }
        return;
    }
    unsigned long index = __atomic_fetch_add_8((void *) &probe_touch_count, 1UL, 0);
    if (index >= PROBE_LOG_ROOM) {
        return;
    }
    struct probe_touch * touch = probe_touches + index;
    touch->address = address;
    touch->reader = reader;
    touch->count = 1;
    touch->write = write;
    touch->arena = arena;
    touch->thread = (unsigned short) thread;
    probe_table[slot] = (uint32_t) index + 1;
}

static void probe_segv(int number, siginfo_t * info, void * context)
{
    uintptr_t address = (uintptr_t) info->si_addr;
    uintptr_t page = address & ~(PROBE_PAGE - 1UL);
    ucontext_t * mine = (ucontext_t *) context;
    size_t slot = (size_t) -1;
    if (probe_frozen) {
        slot = probe_page_slot(page);
    }
    if (slot == (size_t) -1) {
        /* not a page of the graphs: the fault is the program's own, and it ends as it would have */
        signal(SIGSEGV, SIG_DFL);
        signal(SIGTRAP, SIG_DFL);
        return;
    }
    struct probe_opened * self = probe_self();
    probe_note(address, (uintptr_t) mine->uc_mcontext.gregs[REG_RIP], (unsigned char) ((mine->uc_mcontext.gregs[REG_ERR] >> 1) & 1), probe_tags[slot]);
    if (mprotect((void *) page, PROBE_PAGE, PROT_READ | PROT_WRITE) != 0) {
        probe_failures++;
    }
    if (probe_exact && probe_step_limit != 0 && probe_stepped >= probe_step_limit) {
        /* enough steps: from here a page stays open after its first fault */
        probe_exact = 0;
        probe_switched = 1;
    }
    if (probe_exact) {
        if (self->count < 4) {
            self->pages[self->count] = page;
            self->count = (unsigned char) (self->count + 1);
        }
        mine->uc_mcontext.gregs[REG_EFL] |= 0x100UL;
    }
}

static void probe_trap(int number, siginfo_t * info, void * context)
{
    ucontext_t * mine = (ucontext_t *) context;
    struct probe_opened * self = probe_self();
    mine->uc_mcontext.gregs[REG_EFL] &= ~0x100UL;
    while (self->count != 0) {
        self->count = (unsigned char) (self->count - 1);
        if (mprotect((void *) self->pages[self->count], PROBE_PAGE, PROT_NONE) != 0) {
            probe_failures++;
        }
    }
    probe_stepped++;
}

/* the chunks of the copy: a block that begins at a page and holds whole pages. The kernel asks the heap for its blocks as they
   are, and a page of the heap holds the head of one chunk and the tail of another: whole pages alone would close nothing of a
   chunk of 4 KiB. A chunk that is not the tail of its chain is never written again (no rewind ran before R0): all its pages are
   closed, its unused end with them; the tail is closed below its used bytes */
size_t lmx_probe_capacity(size_t bytes)
{
    return (bytes + PROBE_PAGE - 1UL) & ~(PROBE_PAGE - 1UL);
}

void * lmx_probe_allocate(size_t bytes)
{
    void * block = 0;
    if (posix_memalign(&block, PROBE_PAGE, bytes) != 0) {
        return 0;
    }
    return block;
}

static void probe_chain(KernelChunk * chunk, KernelChunk * tail, unsigned char tag)
{
    while (chunk != 0) {
        uintptr_t begin = (uintptr_t) chunk->bytes;
        uintptr_t end = chunk != tail ? begin + chunk->capacity : begin + chunk->used;
        uintptr_t from = (begin + PROBE_PAGE - 1UL) & ~(PROBE_PAGE - 1UL);
        uintptr_t to = end & ~(PROBE_PAGE - 1UL);
        if (chunk != tail && to > from) {
            probe_free[tag] += to - (begin + chunk->used);
        }
        if (to > from) {
            probe_covered[tag] += to - from;
            uintptr_t page;
            for (page = from; page < to; page += PROBE_PAGE) {
                if (probe_page_count == probe_page_room) {
                    size_t wider = 2UL * probe_page_room + 4096UL;
                    uintptr_t * grown = (uintptr_t *) calloc(wider, sizeof(uintptr_t));
                    unsigned char * tags = (unsigned char *) calloc(wider, 1);
                    if (grown == 0 || tags == 0) {
                        return;
                    }
                    memcpy(grown, probe_pages, probe_page_count * sizeof(uintptr_t));
                    memcpy(tags, probe_tags, probe_page_count);
                    free(probe_pages);
                    free(probe_tags);
                    probe_pages = grown;
                    probe_tags = tags;
                    probe_page_room = wider;
                }
                probe_pages[probe_page_count] = page;
                probe_tags[probe_page_count] = tag;
                probe_page_count++;
            }
        }
        if (chunk == tail) {
            probe_uncovered[tag] += chunk->used;
        }
        chunk = chunk->next;
    }
}

static void probe_uncover(unsigned char tag, int open)
{
    size_t i;
    for (i = 0; i < probe_page_count; i++) {
        if (probe_tags[i] != tag) {
            continue;
        }
        int code;
        if (open) {
            code = mprotect((void *) probe_pages[i], PROBE_PAGE, PROT_READ | PROT_WRITE);
        } else {
            code = mprotect((void *) probe_pages[i], PROBE_PAGE, PROT_NONE);
        }
        if (code != 0) {
            probe_failures++;
            /* a page that is not mapped holds nothing that can be read; a mapped one that stays open would be missed */
            if (msync((void *) probe_pages[i], PROBE_PAGE, MS_ASYNC) == 0) {
                write(2, "probe: a mapped page did not close\n", 35);
            }
        }
    }
}

void lmx_probe_freeze(KernelLmx * thread)
{
    const char * setting;
    struct sigaction action;
    size_t i;
    if (thread == 0) {
        return;
    }
    setting = getenv("LMX_PROBE_EXACT");
    if (setting != 0 && setting[0] == '0') {
        probe_exact = 0;
    }
    setting = getenv("LMX_PROBE_STEPS");
    if (setting != 0 && setting[0] != 0) {
        probe_step_limit = strtoul(setting, 0, 10);
    }
    probe_touches = (struct probe_touch *) calloc(PROBE_LOG_ROOM, sizeof(struct probe_touch));
    probe_table = (uint32_t *) calloc(PROBE_TABLE_ENTRIES, sizeof(uint32_t));
    if (probe_touches == 0 || probe_table == 0) {
        probe_exact = 0;
        probe_lost = 1;
    }
    probe_thread = thread;
    probe_arena = PROBE.THREAD.ARENA(thread);
    probe_canonical = PROBE.CANONICAL(probe_arena);
    probe_chain(probe_arena->first, probe_arena->last, 1);
    probe_chain(probe_arena->eternal_first, probe_arena->eternal_last, 1);
    if (probe_canonical != 0) {
        probe_chain(probe_canonical->first, probe_canonical->last, 2);
        probe_chain(probe_canonical->eternal_first, probe_canonical->eternal_last, 2);
    }
    for (i = 0; i < 3; i++) {
        probe_uncovered[i] -= probe_covered[i];
    }
    if (probe_pages != 0) {
        size_t kept = 0;
        qsort(probe_pages, probe_page_count, sizeof(uintptr_t), probe_compare);
        /* two chunks may name one page: it is kept once */
        for (i = 0; i < probe_page_count; i++) {
            size_t j = i;
            unsigned char tag = 0;
            while (j < probe_page_count && probe_pages[j] == probe_pages[i]) {
                if (probe_tags[j] == 1) {
                    tag = 1;
                } else if (tag == 0) {
                    tag = probe_tags[j];
                }
                j++;
            }
            probe_pages[kept] = probe_pages[i];
            probe_tags[kept] = tag;
            kept++;
            i = j - 1;
        }
        probe_page_count = kept;
        for (i = 0; i < probe_page_count; i++) {
            probe_pages_of[probe_tags[i]]++;
        }
    }
    memset(&action, 0, sizeof(action));
    action.sa_sigaction = probe_segv;
    action.sa_flags = SA_SIGINFO;
    sigemptyset(&action.sa_mask);
    sigaction(SIGSEGV, &action, 0);
    action.sa_sigaction = probe_trap;
    sigaction(SIGTRAP, &action, 0);
    probe_uncover(1, 0);
    probe_uncover(2, 0);
    probe_frozen = 1;
}

static void lmx_probe_dump(void)
{
    GraphWalkState * walk = PROBE.WALK.OPEN(probe_arena, PROBE.THREAD.GRAPH(probe_thread));
    unsigned long cells = 0;
    int what;
    if (walk == 0) {
        fprintf(probe_out, "P probe: no walk of the graph of the program\n");
        return;
    }
    for (;;) {
        what = PROBE.WALK.STEP(walk);
        if (what == 0) {
            break;
        }
        if (what < 0) {
            fprintf(probe_out, "P probe: the walk ran short\n");
            break;
        }
        if (what == 1 || what == 2) {
            KernelLmx * place = walk->place;
            size_t bytes = walk->type == 0 ? 0 : (size_t) PROBE.TYPE.BYTES(walk->type);
            char * text = "";
            int length = 0;
            if (walk->name != 0 && walk->name->storage != 0) {
                text = (char *) walk->name->storage;
                length = (int) walk->name->length;
            }
            fprintf(probe_out, "S %lx %lx %lx %lx %lx %d %.*s\n", (unsigned long) (uintptr_t) place, (unsigned long) (uintptr_t) place->parent,
                (unsigned long) (uintptr_t) (bytes == sizeof(KernelLmx) ? place->storage : 0), (unsigned long) (uintptr_t) walk->slot, (unsigned long) bytes, what == 1 ? 0 : 1, length, text);
            cells++;
        }
    }
    PROBE.WALK.CLOSE(walk);
    fprintf(probe_out, "P probe: the graph of the program holds %lu cells\n", cells);
}

void lmx_probe_report(KernelLmx * thread)
{
    const char * name = getenv("LMX_PROBE_OUT");
    FILE * maps;
    char line[512];
    size_t i;
    unsigned long count;
    if (!probe_frozen) {
        return;
    }
    probe_frozen = 0;
    probe_uncover(1, 1);
    probe_uncover(2, 1);
    probe_out = stdout;
    if (name != 0 && name[0] != 0) {
        probe_out = fopen(name, "w");
        if (probe_out == 0) {
            probe_out = stdout;
        }
    }
    setvbuf(probe_out, 0, _IOFBF, 1 << 20);
    count = probe_touch_count;
    if (count > PROBE_LOG_ROOM) {
        count = PROBE_LOG_ROOM;
    }
    fprintf(probe_out, "P probe: exact %d, switched %d, stepped %lu, pages %lu (the arena of the program %lu, its canonical arena %lu), failures %lu\n",
        probe_exact, probe_switched, probe_stepped, (unsigned long) probe_page_count, probe_pages_of[1], probe_pages_of[2], probe_failures);
    fprintf(probe_out, "P probe: closed bytes: the arena of the program %lu, its canonical arena %lu; of them the unused ends of the full chunks: %lu, %lu; the bytes of the graph not closed (the tail page of each chain): %lu, %lu\n",
        probe_covered[1], probe_covered[2], probe_free[1], probe_free[2], probe_uncovered[1], probe_uncovered[2]);
    fprintf(probe_out, "P probe: touches %lu (distinct addresses and readers), lost %lu\n", count, probe_lost);
    {
        /* what stands on each touched page of a part: its first words, read after the thaw; the TYPEs of the arena's roots */
        KernelRootFields * roots = (KernelRootFields *) (probe_canonical != 0 ? probe_canonical : probe_arena)->root->storage;
        uintptr_t * seen = (uintptr_t *) calloc(probe_page_count + 1, sizeof(uintptr_t));
        size_t seen_count = 0;
        unsigned long t;
        fprintf(probe_out, "Y meta %lx\nY size %lx\nY pointer %lx\nY structure %lx\nY character %lx\nY integer %lx\nY characters %lx\nY name %lx\n",
            (unsigned long) (uintptr_t) roots->meta, (unsigned long) (uintptr_t) roots->size, (unsigned long) (uintptr_t) roots->pointer,
            (unsigned long) (uintptr_t) roots->structure, (unsigned long) (uintptr_t) roots->character, (unsigned long) (uintptr_t) roots->integer,
            (unsigned long) (uintptr_t) roots->characters, (unsigned long) (uintptr_t) roots->name);
        for (t = 0; seen != 0 && t < probe_touch_count && t < PROBE_LOG_ROOM; t++) {
            uintptr_t page = probe_touches[t].address & ~(PROBE_PAGE - 1UL);
            size_t slot = probe_page_slot(page);
            if (slot == (size_t) -1 || seen[slot] != 0) {
                continue;
            }
            seen[slot] = 1;
            {
                const uintptr_t * w = (const uintptr_t *) page;
                fprintf(probe_out, "O %lx %lx %lx %lx %lx\n", (unsigned long) page, (unsigned long) w[0], (unsigned long) w[1],
                    (unsigned long) w[2], (unsigned long) w[3]);
            }
        }
        free(seen);
    }
    fprintf(probe_out, "F %lx main\n", (unsigned long) (uintptr_t) main);
    PROBE.KNOWN
    lmx_probe_dump();
    maps = fopen("/proc/self/maps", "r");
    if (maps != 0) {
        while (fgets(line, sizeof(line), maps) != 0) {
            if (strstr(line, " r-xp ") != 0) {
                fprintf(probe_out, "M %s", line);
            }
        }
        fclose(maps);
    }
    for (i = 0; i < count; i++) {
        struct probe_touch * touch = probe_touches + i;
        fprintf(probe_out, "A %lx %lx %lu %u %u %u\n", (unsigned long) touch->address, (unsigned long) touch->reader, touch->count,
            touch->write, touch->arena, touch->thread);
    }
    if (probe_out != stdout) {
        fclose(probe_out);
    }
}
