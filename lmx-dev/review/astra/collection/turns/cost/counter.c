/* Linux x86-64. Count single-step traps of this program's two Interpreter.run
 * calls, including user-space callees. Also count each indicated operation,
 * from entry through ret. No samples, timers or hardware events. */
#define _GNU_SOURCE
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <ucontext.h>
extern void group_op(void), slice_op(void), list_op(void);
uintptr_t stop_at;
typedef struct {
    uintptr_t end;
    unsigned long long start, count, calls;
} Scope;
static struct {
    unsigned long long steps;
    Scope grouped, slice, list;
} run[2];
static volatile sig_atomic_t next;

static inline void within(Scope *slot, uintptr_t entry, uintptr_t pc, uintptr_t sp,
                          unsigned long long now)
{
    if (pc == entry) {
        if (slot->end) _Exit(81);
        slot->start = now;
        slot->end = *(uintptr_t *)sp;
        ++slot->calls;
    } else if (pc == slot->end) {
        slot->count += now - slot->start;
        slot->end = 0;
    }
}

static void tick(int sig, siginfo_t *info, void *raw)
{
    greg_t *g = ((ucontext_t *)raw)->uc_mcontext.gregs;
    uintptr_t pc = g[REG_RIP], sp = g[REG_RSP];
    int n = next;
    if (n >= 2 || info->si_code != TRAP_TRACE) _Exit(82);
    unsigned long long now = ++run[n].steps;
    within(&run[n].grouped, (uintptr_t)group_op, pc, sp, now);
    within(&run[n].slice, (uintptr_t)slice_op, pc, sp, now);
    within(&run[n].list, (uintptr_t)list_op, pc, sp, now);
    if (pc == stop_at) {
        g[REG_EFL] &= ~0x100;
        ++next;
    }
}

__attribute__((constructor)) static void install(void)
{
    struct sigaction act = { .sa_sigaction = tick, .sa_flags = SA_SIGINFO };
    if (sigaction(SIGTRAP, &act, NULL)) { perror("sigaction"); exit(83); }
}

__attribute__((destructor)) static void report(void)
{
    if (next != 2) { fputs("missing interpreter calls\n", stderr); _Exit(84); }
    for (int i = 0; i < 2; ++i) {
        Scope *s = i ? &run[i].slice : &run[i].grouped;
        Scope *l = &run[i].list;
        if (s->end || l->end || s->calls != 7 || l->calls != 7*i ||
            !s->count || (i && !l->count)) _Exit(85);
        printf("%s %llu %llu %llu %llu\n", i ? "slice" : "group",
               s->calls, run[i].steps, s->count, l->count);
    }
}
