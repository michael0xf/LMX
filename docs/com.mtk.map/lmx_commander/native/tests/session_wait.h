#ifndef NC_TEST_SESSION_WAIT_H
#define NC_TEST_SESSION_WAIT_H
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <sys/wait.h>
#include <port_frame.h>

/* Delay only the publication of one real child's status. All children still
   receive their signals, get reaped by the session book and own real pipes. */
static struct {
    pid_t pid;
    int input, output, signals, reaped;
} watched[3];
static int watching, polls, bad_stop;
static unsigned phases;
static void watch_session(pid_t pid, int input, int output) {
    watched[watching].pid = pid;
    watched[watching].input = input;
    watched[watching++].output = output;
}
static int session_kill(pid_t pid, int sig) {
    for (int i=0; i<watching; i++)
        if (pid == -watched[i].pid && sig == SIGKILL) watched[i].signals++;
    return kill(pid,sig);
}
static pid_t session_waitpid(pid_t pid, int *status, int flags) {
    for (int i=0; i<watching; i++) {
        if (pid != watched[i].pid) continue;
        if (!(flags & WNOHANG)) bad_stop = 1;
        for (int j=0; j<watching; j++)
            if (watched[j].signals != 1) bad_stop = 1;
        if (nc_terminal_phase >= 0) phases |= 1U << nc_terminal_phase;
        if (i == 0 && ++polls <= 32) return 0;
        if (i == 0 && polls == 33) { errno = EINTR; return -1; }
        pid_t got = waitpid(pid,status,flags);
        if (got == pid) watched[i].reaped++;
        return got;
    }
    return waitpid(pid,status,flags);
}
static int sessions_stopped(void) {
    if (watching != 3 || bad_stop || !(phases & (phases-1))) return 0;
    for (int i=0; i<watching; i++) {
        if (watched[i].signals != 1 || watched[i].reaped != 1 ||
            fcntl(watched[i].input,F_GETFD) != -1 || errno != EBADF ||
            fcntl(watched[i].output,F_GETFD) != -1 || errno != EBADF) return 0;
    }
    watching = 0;
    return 1;
}
#define kill session_kill
#define waitpid session_waitpid
#endif
