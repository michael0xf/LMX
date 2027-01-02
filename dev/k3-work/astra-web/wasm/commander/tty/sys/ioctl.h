#ifndef LMX_WASI_TTY_IOCTL_H
#define LMX_WASI_TTY_IOCTL_H
#include_next <sys/ioctl.h>
#include <errno.h>
#define __NEED_struct_winsize
#include <bits/alltypes.h>

#define TIOCGWINSZ 0x5413
__attribute__((import_module("lmx_tty"), import_name("size")))
unsigned lmx_tty_size(void);

static inline int lmx_tty_ioctl(int fd, int request, void *arg) {
    if (request != TIOCGWINSZ) return ioctl(fd, request, arg);
    if (fd != 0 && fd != 1) { errno = ENOTTY; return -1; }
    unsigned size = lmx_tty_size();
    /* Node reports character dimensions only. NcConsole calculates
       pixel aspect ratios itself when the final two fields are zero. */
    *(struct winsize *)arg = (struct winsize){size >> 16, size & 65535, 0, 0};
    return 0;
}
#define ioctl(fd, req, arg) lmx_tty_ioctl((fd), (req), (arg))
#endif
