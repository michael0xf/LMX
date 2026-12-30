#ifndef LMX_DOS_PLATFORM_H
#define LMX_DOS_PLATFORM_H
#ifndef __DJGPP__
#error "FreeDOS needs DJGPP and DPMI"
#endif
#include "../abi.h"
#include <crt0.h>
#include <string.h>
#include <unistd.h>
#include <errno.h>
/* DJGPP startup reads this from the single generated translation unit.
   Match Platform.thread_stack for the initial thread as well as workers. */
unsigned _stklen = 8U * 1024U * 1024U;
/* The target C library supplies the full path from the DOS environment.
   Only the kernel's executable-location query has this spelling. */
static inline int lmx_dos_readlink(const char *name, char *out, size_t n)
{
    if (strcmp(name, "/proc/self/exe") != 0) return readlink(name, out, n);
    if (!__dos_argv0 || !*__dos_argv0) { errno = ENOENT; return -1; }
    size_t len = strlen(__dos_argv0);
    if (len > n) len = n;
    memcpy(out, __dos_argv0, len);
    return (int)len;
}
#define readlink lmx_dos_readlink
#endif
