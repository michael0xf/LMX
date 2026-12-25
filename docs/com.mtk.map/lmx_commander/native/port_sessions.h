#ifndef LMX_COMMANDER_PORT_SESSIONS_H
#define LMX_COMMANDER_PORT_SESSIONS_H

/* POSIX endpoint. Ownership, launch order, input buffering, log and VT
   interpretation belong to sessions.lm2. The opaque handle never leaves
   the Commander process. This port runs on the single UI thread. */
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <termios.h>
#include <unistd.h>

typedef struct {
    pid_t pid;
    int out, in;
} CmEndpoint;

static int cm_session_size(int fd, int rows, int cols)
{
    struct winsize ws = {0};
    ws.ws_row = (unsigned short)rows;
    ws.ws_col = (unsigned short)cols;
    return ioctl(fd, TIOCSWINSZ, &ws);
}

static int cm_session_resize(void *handle, int rows, int cols)
{
    CmEndpoint *p = (CmEndpoint *)handle;
    return cm_session_size(p->out, rows, cols);
}

static int cm_session_prepare(int fd)
{
    int flags = fcntl(fd, F_GETFL);
    if (flags < 0 || fcntl(fd, F_SETFD, FD_CLOEXEC) < 0) return -1;
    return fcntl(fd, F_SETFL, flags | O_NONBLOCK);
}

/* Both ends on the child are blocking. The parent gets one master fd
   or two independent pipe ends. An exec handshake reports setup errors
   without confusing them with an ordinary command returning 127. */
static void *cm_session_start(const char *cwd, const char *cmd, int tty, int rows, int cols)
{
    int output[2] = {-1, -1}, input[2] = {-1, -1}, ready[2] = {-1, -1};
    char *path, error = 1;
    ssize_t n;
    CmEndpoint *p = (CmEndpoint *)calloc(1, sizeof(*p));
    if (!p) return NULL;
    if (pipe(ready) < 0 || ready[0] < 3 || fcntl(ready[1], F_SETFD, FD_CLOEXEC) < 0)
        goto fail;
    if (tty) {
        output[0] = posix_openpt(O_RDWR | O_NOCTTY);
        if (output[0] < 0 || grantpt(output[0]) < 0 || unlockpt(output[0]) < 0)
            goto fail;
        path = ptsname(output[0]);
        if (!path) goto fail;
        output[1] = open(path, O_RDWR | O_NOCTTY);
        if (output[1] < 0 || cm_session_size(output[1], rows, cols) < 0) goto fail;
    } else {
        if (pipe(output) < 0 || pipe(input) < 0 || cm_session_prepare(input[1]) < 0)
            goto fail;
    }
    if (cm_session_prepare(output[0]) < 0) goto fail;
    p->pid = fork();
    if (p->pid < 0) goto fail;
    if (!p->pid) {
        close(ready[0]);
        close(output[0]);
        if (!tty) close(input[1]);
        if (setsid() < 0 || (tty && ioctl(output[1], TIOCSCTTY, 0) < 0) ||
            dup2(tty ? output[1] : input[0], STDIN_FILENO) < 0 ||
            dup2(output[1], STDOUT_FILENO) < 0 || dup2(output[1], STDERR_FILENO) < 0 ||
            chdir(cwd) < 0)
            goto child_error;
        close(output[1]);
        if (!tty) close(input[0]);
        signal(SIGINT, SIG_DFL);
        signal(SIGQUIT, SIG_DFL);
        signal(SIGPIPE, SIG_DFL);
        signal(SIGHUP, SIG_DFL);
        signal(SIGTERM, SIG_DFL);
        signal(SIGTSTP, SIG_DFL);
        if (tty) setenv("TERM", "xterm-256color", 1);
        execl("/bin/sh", "sh", "-c", cmd, (char *)0);
child_error:
        do n = write(ready[1], &error, 1); while (n < 0 && errno == EINTR);
        _exit(127);
    }
    close(ready[1]);
    ready[1] = -1;
    do n = read(ready[0], &error, 1); while (n < 0 && errno == EINTR);
    if (n != 0) {
        if (n < 0) kill(p->pid, SIGKILL);
        while (waitpid(p->pid, NULL, 0) < 0 && errno == EINTR) {}
        goto fail;
    }
    close(ready[0]);
    close(output[1]);
    if (!tty) close(input[0]);
    p->out = output[0];
    p->in = tty ? output[0] : input[1];
    return p;
fail:
    if (output[0] >= 0) close(output[0]);
    if (output[1] >= 0) close(output[1]);
    if (input[0] >= 0) close(input[0]);
    if (input[1] >= 0) close(input[1]);
    if (ready[0] >= 0) close(ready[0]);
    if (ready[1] >= 0) close(ready[1]);
    free(p);
    return NULL;
}

/* Positive = bytes transferred, zero = retry next turn, -1 = EOF/error. */
static int cm_session_read(void *handle, char *bytes, int room)
{
    CmEndpoint *p = (CmEndpoint *)handle;
    ssize_t n = read(p->out, bytes, (size_t)room);
    if (n > 0) return (int)n;
    if (n < 0 && (errno == EAGAIN || errno == EWOULDBLOCK || errno == EINTR)) return 0;
    return -1;
}

static int cm_session_write(void *handle, const char *bytes, int count)
{
    CmEndpoint *p = (CmEndpoint *)handle;
    struct sigaction ignore, saved;
    ssize_t n;
    int retry;
    if (p->in < 0) return -1;
    /* A process may close stdin just before a write to the anonymous pipe. */
    ignore.sa_handler = SIG_IGN;
    ignore.sa_flags = 0;
    sigemptyset(&ignore.sa_mask);
    if (sigaction(SIGPIPE, &ignore, &saved) < 0) return -1;
    n = write(p->in, bytes, (size_t)count);
    retry = (errno == EAGAIN || errno == EWOULDBLOCK || errno == EINTR);
    sigaction(SIGPIPE, &saved, NULL);
    if (n < 0 && retry) return 0;
    return (int)n;
}

static void cm_session_eof(void *handle)
{
    CmEndpoint *p = (CmEndpoint *)handle;
    if (p->in >= 0 && p->in != p->out) {
        close(p->in);
        p->in = -1;
    }
}

static int cm_session_wait(void *handle, int cancel)
{
    CmEndpoint *p = (CmEndpoint *)handle;
    pid_t result;
    int status;
    if (cancel) {
        /* The exec handshake established a private session before start
           returned. Include a possible foreground job of an interactive shell. */
        pid_t fg = tcgetpgrp(p->out);
        if (fg > 0 && fg != getpgrp() && fg != p->pid) kill(-fg, SIGKILL);
        kill(-p->pid, SIGKILL);
    }
    do result = waitpid(p->pid, &status, cancel ? 0 : WNOHANG); while (result < 0 && errno == EINTR);
    if (!result) return -1;
    cm_session_eof(p);
    close(p->out);
    free(p);
    if (result < 0) return 255;
    if (WIFEXITED(status)) return WEXITSTATUS(status);
    if (WIFSIGNALED(status)) return 128 + WTERMSIG(status);
    return 255;
}
#endif
