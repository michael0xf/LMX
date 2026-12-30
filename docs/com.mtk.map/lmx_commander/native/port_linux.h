#ifndef LMX_COMMANDER_LINUX_H
#define LMX_COMMANDER_LINUX_H
#include <stdio.h>
#include <stdlib.h>
#include <locale.h>
#include <signal.h>
#include <termios.h>
#include <sys/ioctl.h>
#include <poll.h>
#include "assets.h"
#include "port_frame.h"
#define nc_drives 0
#define nc_conpty_available() 0

/* The POSIX system headers expose these records as struct tags. */
typedef struct termios NcLineSettings;
typedef struct winsize NcWindowSize;
typedef struct pollfd NcInputPoll;

/* The C signal callback must be async-signal-safe. The exit callback
   must work even after L2's graph and arena have been released. */
static volatile sig_atomic_t nc_stopped;
static struct termios nc_saved;
static int nc_raw;
static int (*nc_bracket)(int);
static void nc_quit_signal(int sig) { nc_stopped = sig; }
static void nc_restore(void) {
    if (!nc_raw) return;
    nc_raw = 0;
    if (!nc_plain) fputs("\033[?2004l\033[?1006l\033[?1002l\033[?1000l\033[m\033[?25h\033[?7h\033[?1049l", stdout);
    fflush(stdout);
    tcsetattr(0, TCSANOW, &nc_saved);
}
static void nc_capture(const struct termios *original) {
#if defined(__APPLE__)
    /* The C.UTF-8 locale is not present on every release of macOS. */
    if (MB_CUR_MAX < 4) setlocale(LC_CTYPE, "UTF-8");
#endif
    const char *term=getenv("TERM");
    nc_plain = term && !strcmp(term,"dumb");
    nc_saved = *original;
    nc_raw = 1;
    atexit(nc_restore);
    signal(SIGTERM, nc_quit_signal);
    signal(SIGHUP, nc_quit_signal);
    signal(SIGINT, nc_quit_signal);
    signal(SIGPIPE, SIG_IGN);
}
#endif
