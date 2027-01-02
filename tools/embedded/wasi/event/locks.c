
/* Each worker has its own stack and shares the heap with the coordinator.
 * All calls that can allocate in the shared evbuffer are inside its lock. */
#include <errno.h>
#include <stdatomic.h>
#include <stdint.h>
typedef _Atomic(int) word;
_Static_assert(sizeof(pthread_mutex_t) >= sizeof(word), "atomic mutex storage");
static _Alignas(16) unsigned char stacks[2][1024*1024];

uintptr_t stack_top(int lane) {
    return (uintptr_t)(stacks[lane] + sizeof(stacks[lane]));
}

int pthread_mutex_init(pthread_mutex_t *m, const pthread_mutexattr_t *attr) {
    if (attr) return ENOTSUP;
    atomic_init((word *)m, 0);
    return 0;
}
int pthread_mutex_destroy(pthread_mutex_t *m) {
    return atomic_load((word *)m) ? EBUSY : 0;
}
int pthread_mutex_trylock(pthread_mutex_t *m) {
    return atomic_exchange((word *)m, 1) ? EBUSY : 0;
}
int pthread_mutex_lock(pthread_mutex_t *m) {
    while (pthread_mutex_trylock(m) == EBUSY)
        __builtin_wasm_memory_atomic_wait32((int *)m, 1, -1LL);
    return 0;
}
int pthread_mutex_unlock(pthread_mutex_t *m) {
    if (!atomic_exchange((word *)m, 0)) return EPERM;
    __builtin_wasm_memory_atomic_notify((int *)m, 1);
    return 0;
}

void *lock_new(void) { return evthread_posix_lock_alloc(0); }
void lock_free(void *p) { evthread_posix_lock_free(p, 0); }
int lock_enter(void *p) { return evthread_posix_lock(0, p); }
int lock_try(void *p) { return evthread_posix_lock(EVTHREAD_TRY, p); }
int lock_leave(void *p) { return evthread_posix_unlock(0, p); }
