/* Darwin host shim for the POSIX (linux) seed and recipe C (Mac self-build, 5 Dec 2026).
 *
 * macOS provides CLOCK_MONOTONIC and clock_gettime, but not pthread_condattr_setclock.
 * The linux seed arms deadline condvars with a monotonic absolute time; without setclock
 * the condvar stays on the default (realtime) clock, so the wait expires immediately and
 * close aborts ("overall close deadline expired"). Map CLOCK_MONOTONIC to CLOCK_REALTIME
 * for this translation unit so clock_gettime and the default condvar clock agree, and
 * stub setclock as a successful no-op. A real Darwin os: branch in L2 can replace this.
 */
#ifndef LMX_DARWIN_PTHREAD_SHIM_H
#define LMX_DARWIN_PTHREAD_SHIM_H

#if defined(__APPLE__)

#include <errno.h>
#include <pthread.h>
#include <time.h>

#if defined(CLOCK_MONOTONIC)
#undef CLOCK_MONOTONIC
#endif
#define CLOCK_MONOTONIC CLOCK_REALTIME

static inline int pthread_condattr_setclock(pthread_condattr_t *attr, clockid_t clock_id)
{
    (void)attr;
    (void)clock_id;
    return 0;
}

#endif /* __APPLE__ */

#endif /* LMX_DARWIN_PTHREAD_SHIM_H */
