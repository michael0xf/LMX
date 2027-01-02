#ifndef LMX_WASI_TTY_TERMIOS_H
#define LMX_WASI_TTY_TERMIOS_H
#include <errno.h>

/* Node's TTY exposes two modes. Keep the host settings on the host.
   NcConsole toggles exactly the flags below to switch to raw input. */
#define ECHO    1
#define ICANON  2
#define IEXTEN  4
#define ISIG    8
#define IXON    1
#define ICRNL   2
#define INLCR   4
#define IGNCR   8
#define ISTRIP 16
#define VMIN    0
#define VTIME   1
#define TCSANOW 0

struct termios {
    unsigned c_lflag, c_iflag;
    unsigned char c_cc[2];
};

__attribute__((import_module("lmx_tty"), import_name("raw")))
int lmx_tty_raw(int mode);

static inline int tcgetattr(int fd, struct termios *t) {
    if (fd != 0) { errno = ENOTTY; return -1; }
    int raw = lmx_tty_raw(-1);
    if (raw < 0) { errno = EIO; return -1; }
    *t = (struct termios){raw ? 0 : ECHO | ICANON | IEXTEN | ISIG,
                          raw ? 0 : IXON | ICRNL, {1, 0}};
    return 0;
}

static inline int tcsetattr(int fd, int action, const struct termios *t) {
    if (fd != 0) { errno = ENOTTY; return -1; }
    int raw = t->c_lflag == 0 && t->c_iflag == 0;
    if (action != TCSANOW || t->c_cc[VMIN] != 1 || t->c_cc[VTIME] ||
        (!raw && (t->c_lflag != (ECHO | ICANON | IEXTEN | ISIG) ||
                  t->c_iflag != (IXON | ICRNL)))) {
        errno = ENOTSUP;
        return -1;
    }
    if (lmx_tty_raw(raw) != raw) { errno = EIO; return -1; }
    return 0;
}
#endif
