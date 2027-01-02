#ifndef LMX_WASI_TTY_POLL_H
#define LMX_WASI_TTY_POLL_H
#include_next <poll.h>

__attribute__((import_module("lmx_tty"), import_name("poll")))
int lmx_tty_wait(int timeout_ms);

static inline int lmx_tty_poll(struct pollfd *fds, nfds_t count, int timeout) {
    if (count == 1 && fds[0].fd == 0 && fds[0].events == POLLIN) {
        int ready = lmx_tty_wait(timeout);
        fds[0].revents = ready < 0 ? POLLHUP : ready ? POLLIN : 0;
        return ready != 0;
    }
    return poll(fds, count, timeout);
}
#define poll(fds, n, ms) lmx_tty_poll((fds), (n), (ms))
#endif
