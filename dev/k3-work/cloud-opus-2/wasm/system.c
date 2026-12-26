/* What the libc of a system with one thread answers so that the kernel cannot go by it. Linked beside the C of a product; the kernel's C is not changed.
   1. The stack: the kernel stops a program in words at the end of its stack (html/LMX_semantics, the limit of automatic checks) and asks the system for the bound; this libc says nothing.
      WebAssembly has two stacks: this one, in the memory, whose bounds the linker knows, and the engine's own, whose size no program can ask. The host that knows how much its engine
      holds says in LMX_STACK how many bytes of this one a program may take, so that this one ends first.
   2. Another Thread: the libc refuses it by a number alone; here in words too, at the moment it is asked for.
   3. A wait with a time: the kernel counts it by the clock that does not step back, this libc by the other one, and it would be over at once. */
#define _GNU_SOURCE
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

extern char __stack_low, __stack_high;

int pthread_getattr_np(pthread_t thread, pthread_attr_t *made)
{
    size_t whole = (size_t)(&__stack_high - &__stack_low), size = whole;
    const char *said = getenv("LMX_STACK");
    (void)thread;
    if (said) size = (size_t)strtoul(said, 0, 10);
    if (size == 0 || size > whole) size = whole;
    pthread_attr_init(made);
    return pthread_attr_setstack(made, &__stack_high - size, size);
}

int pthread_create(pthread_t *restrict made, const pthread_attr_t *restrict asked, void *(*entry)(void *), void *restrict given)
{
    (void)made; (void)asked; (void)entry; (void)given;
    fputs("lmx: this system runs one Thread: another one is not started\n", stderr);
    return EAGAIN;
}

int pthread_cond_timedwait(pthread_cond_t *restrict bell, pthread_mutex_t *restrict lock, const struct timespec *restrict until)
{
    int came;
    (void)bell; (void)lock;
    came = clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, until, 0);
    return came == 0 ? ETIMEDOUT : came == EINTR ? 0 : came;
}
