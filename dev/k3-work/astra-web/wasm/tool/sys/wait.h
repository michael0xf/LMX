#ifndef LMX_WASI_TOOL_WAIT_H
#define LMX_WASI_TOOL_WAIT_H
#include <errno.h>
#include <sys/types.h>

/* Tool's POSIX batch test driver normally forks one child per case. WASI
   preview 1 has no processes. Decline that mode at the first fork, before
   the redirect, alarm or wait. Regular translations use none of these. */
static inline pid_t fork(void) { errno = ENOSYS; return -1; }
static inline pid_t waitpid(pid_t pid, int *status, int options)
{
    (void)pid; (void)status; (void)options;
    errno = ENOSYS;
    return -1;
}
static inline int dup2(int fd, int target)
{
    (void)fd; (void)target;
    errno = ENOSYS;
    return -1;
}
static inline unsigned alarm(unsigned seconds)
{
    (void)seconds;
    errno = ENOSYS;
    return 0;
}
#endif
