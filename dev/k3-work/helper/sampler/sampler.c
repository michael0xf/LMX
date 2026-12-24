/* sampler.c (helper, 22 December 2026): a sampler of a C program that does not touch its C (the order of Opus, 22 December).
 *
 * Load it with LD_PRELOAD: the constructor opens SAMPLER_OUT (default samples.bin) and starts an ITIMER_PROF timer (CPU time,
 * 5 ms) with a SIGPROF handler. The handler takes the program counter of the interrupted code and three return addresses from
 * the frame pointers (the C of the tool is compiled by TinyCC, which keeps the frame pointer), and writes the record of four
 * 64-bit little-endian addresses at once with write(2), which is allowed in a signal handler. No atexit is used: the atexit
 * of the TinyCC runtime is not glibc's, so a dump at exit never ran; with write(2) each sample is in the file as it is taken.
 * The frame chain is followed only between the interrupted stack pointer and __libc_stack_end, the top of the main stack.
 *
 * Build: sh build.sh (the pinned TinyCC 0.9.27, -shared). Use: LD_PRELOAD=libsampler.so SAMPLER_OUT=f ./program ...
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

/* the frames of a sample: the program counter and DEPTH - 1 return addresses; 4 by default, build.sh takes SAMPLER_DEPTH */
#ifndef DEPTH
#define DEPTH 4
#endif

extern void *__libc_stack_end;

static int fd = -1;

static void handler(int sig, siginfo_t *info, void *context)
{
    ucontext_t *uc = (ucontext_t *) context;
    uint64_t rec[DEPTH];
    uint64_t fp, sp, top, next;
    int k;
    (void) sig;
    (void) info;
    rec[0] = (uint64_t) uc->uc_mcontext.gregs[REG_RIP];
    fp = (uint64_t) uc->uc_mcontext.gregs[REG_RBP];
    sp = (uint64_t) uc->uc_mcontext.gregs[REG_RSP];
    top = (uint64_t) __libc_stack_end;
    for (k = 1; k < DEPTH; k++) {
        if (fp < sp || fp + 16 > top || (fp & 7) != 0) {
            rec[k] = 0;
            continue;
        }
        rec[k] = *(uint64_t *) (fp + 8);
        next = *(uint64_t *) fp;
        fp = (next <= fp) ? 0 : next;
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

/* TinyCC 0.9.27 neither puts a constructor into .init_array (which glibc runs) nor honours the section attribute for it (the
 * pointer went to .data). So the start is hooked at the entry of the program: LD_PRELOAD makes this __libc_start_main the one
 * that crt1 calls, it starts the sampler and calls the real __libc_start_main, found with dlsym(RTLD_NEXT). */
typedef int (*libc_start_main_t)(int (*)(int, char **, char **), int, char **, void (*)(void), void (*)(void), void (*)(void),
                                 void *);

int __libc_start_main(int (*main_fn)(int, char **, char **), int argc, char **argv, void (*init)(void), void (*fini)(void),
                      void (*rtld_fini)(void), void *stack_end)
{
    libc_start_main_t real = (libc_start_main_t) dlsym(RTLD_NEXT, "__libc_start_main");
    start();
    return real(main_fn, argc, argv, init, fini, rtld_fini, stack_end);
}
