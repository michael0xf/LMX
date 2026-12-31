#include "wasi_compat.h"
#include <errno.h>

pid_t fork(void)
{
    errno = ENOSYS;
    return -1;
}

int dup2(int from, int to)
{
    (void)from;
    (void)to;
    errno = ENOSYS;
    return -1;
}

unsigned alarm(unsigned seconds)
{
    (void)seconds;
    return 0;
}

pid_t waitpid(pid_t pid, int *status, int options)
{
    (void)pid;
    (void)status;
    (void)options;
    errno = ENOSYS;
    return -1;
}
