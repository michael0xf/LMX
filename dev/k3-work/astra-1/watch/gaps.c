/* Standalone glibc test fixture for the Linux translator. Leave alignment and
   ownership to libc. Only the allocation sizes change, by 0..15 alignment units.
   The sequence is deterministic so a differing output can be reproduced. */
#include <stddef.h>
#include <stdint.h>
#include <stdatomic.h>
#include <stdlib.h>
#include <errno.h>
#include <unistd.h>
#ifndef __GLIBC__
#error "This test fixture needs glibc"
#endif

extern void *__libc_malloc(size_t);
static _Atomic uint32_t counter;
static _Atomic uint32_t seed = 221;

__attribute__((constructor)) static void configure(void) {
    const char *s = getenv("LMX_LAYOUT_SEED");
    if (s && *s) seed = (uint32_t)strtoul(s, NULL, 10);
}

void *malloc(size_t n) {
    uint32_t i = atomic_fetch_add_explicit(&counter, 1, memory_order_relaxed);
    uint32_t x = seed + (i + 1u) * 2654435769u;
    x ^= x >> 16;
    x *= 2246822519u;
    x ^= x >> 13;
    size_t extra = (x & 15u) * _Alignof(max_align_t);
    if (n == 0 || n > PTRDIFF_MAX - extra) return __libc_malloc(n);
    return __libc_malloc(n + extra);
}

/* With a private marker file descriptor the runner can check that this
   layout actually ran. Never mix this observation with a diagnostic. */
__attribute__((destructor)) static void report(void) {
    int saved = errno;
    const char *s = getenv("LMX_LAYOUT_REPORT");
    if (s && *s) {
        int fd = (int)strtol(s, NULL, 10);
        uint32_t count = counter;
        if (fd > 2) {
            ssize_t ignored = write(fd, &count, sizeof count);
            (void)ignored;
        }
    }
    errno = saved;
}
