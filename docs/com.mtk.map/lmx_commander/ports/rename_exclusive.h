#ifndef LMX_OS_RENAME_EXCLUSIVE_H
#define LMX_OS_RENAME_EXCLUSIVE_H
#include <errno.h>
#include <stdio.h>
#if defined(__linux__) && !defined(RENAME_NOREPLACE)
#include <unistd.h>
#include <sys/syscall.h>
#endif
/* The owner, the receipt log and Commander need the same atomic guarantee.
   Never emulate it with a prior existence test followed by renameat(). */
static inline int nc_rename_exclusive(int src, const char *from, int dst, const char *to) {
#if defined(__APPLE__)
    return renameatx_np(src,from,dst,to,RENAME_EXCL);
#elif defined(RENAME_NOREPLACE)
    return renameat2(src,from,dst,to,RENAME_NOREPLACE);
#elif defined(__linux__) && defined(SYS_renameat2)
    /* musl has the Linux syscall number but no renameat2 wrapper.
       1 is RENAME_NOREPLACE in the Linux userspace ABI. */
    return (int)syscall(SYS_renameat2,src,from,dst,to,1U);
#else
    (void)src; (void)from; (void)dst; (void)to;
    errno=ENOTSUP;
    return -1;
#endif
}
#endif
