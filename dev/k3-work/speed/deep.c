/* deep.c (speed, 23 December 2026): helper's sampler.c with the whole call chain. A measurement only.
 * One record is INNER + OUTER 64-bit addresses: the program counter and the nearest return addresses, then the OUTERMOST
 * frames of the same stack (the last one is the entry), so the phase of a sample is told however deep the walk recurses.
 * Unused places are 0. LD_PRELOAD, ITIMER_PROF 5 ms, frame pointers, write(2) per sample, as sampler.c.
 */
#define _GNU_SOURCE 1
#include <signal.h>
#include <sys/time.h>
#include <ucontext.h>
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <dlfcn.h>

#define INNER 40
#define OUTER 24

extern void *__libc_stack_end;

static int fd = -1;

static void handler(int sig, siginfo_t *info, void *context)
{
    ucontext_t *uc = (ucontext_t *) context;
    uint64_t rec[INNER + OUTER];
    uint64_t ring[OUTER];
    uint64_t fp, sp, top, next, ret;
    int k, n, m;
    (void) sig;
    (void) info;
    for (k = 0; k < INNER + OUTER; k++) {
        rec[k] = 0;
    }
    rec[0] = (uint64_t) uc->uc_mcontext.gregs[REG_RIP];
    fp = (uint64_t) uc->uc_mcontext.gregs[REG_RBP];
    sp = (uint64_t) uc->uc_mcontext.gregs[REG_RSP];
    top = (uint64_t) __libc_stack_end;
    n = 1;
    while (fp >= sp && fp + 16 <= top && (fp & 7) == 0) {
        ret = *(uint64_t *) (fp + 8);
        if (n < INNER) {
            rec[n] = ret;
        }
        ring[n % OUTER] = ret;
        n++;
        next = *(uint64_t *) fp;
        fp = (next <= fp) ? 0 : next;
    }
    m = n - 1 < OUTER ? n - 1 : OUTER;
    for (k = 0; k < m; k++) {
        rec[INNER + OUTER - 1 - k] = ring[(n - 1 - k) % OUTER];
    }
    if (fd >= 0) {
        (void) write(fd, rec, sizeof rec);
    }
}

static void start(void)
{
    const char *path = getenv("SAMPLER_OUT");
    struct sigaction sa;
    struct itimerval it;
    if (path == 0) {
        path = "samples.bin";
    }
    fd = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd < 0) {
        return;
    }
    memset(&sa, 0, sizeof sa);
    sa.sa_sigaction = handler;
    sa.sa_flags = SA_SIGINFO | SA_RESTART;
    sigemptyset(&sa.sa_mask);
    sigaction(SIGPROF, &sa, 0);
    it.it_interval.tv_sec = 0;
    it.it_interval.tv_usec = 5000;
    it.it_value = it.it_interval;
    setitimer(ITIMER_PROF, &it, 0);
}

typedef int (*libc_start_main_t)(int (*)(int, char **, char **), int, char **, void (*)(void), void (*)(void), void (*)(void),
                                 void *);

int __libc_start_main(int (*main_fn)(int, char **, char **), int argc, char **argv, void (*init)(void), void (*fini)(void),
                      void (*rtld_fini)(void), void *stack_end)
{
    libc_start_main_t real = (libc_start_main_t) dlsym(RTLD_NEXT, "__libc_start_main");
    start();
    return real(main_fn, argc, argv, init, fini, rtld_fini, stack_end);
}
