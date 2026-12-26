#ifndef LMX_NAMED_PTY_H
#define LMX_NAMED_PTY_H
/* A single executable, configured on the owner. Neither command arguments
   nor environment variables are read from the requesting machine. */
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#define NC_OWNER_TERMINAL 1
#include "../../../lmx_commander/native/win/port_sessions.h"
#undef NC_OWNER_TERMINAL

typedef struct { int slot; } NtPty;

static const char *nt_program(void) {
    static char utf8[4 * MAX_PATH];
    WCHAR name[MAX_PATH];
    DWORD n = GetEnvironmentVariableW(L"LMX_SHARE_PROGRAM", name, MAX_PATH);
    if (!n || n >= MAX_PATH ||
        !WideCharToMultiByte(CP_UTF8, 0x80, name, -1, utf8, sizeof utf8, NULL, NULL))
        return NULL;
    return utf8;
}
static int nt_drive_path(const char *path, WCHAR *dst) {
    if (path[0] == '/') ++path;
    if (!((*path >= 'A' && *path <= 'Z') || (*path >= 'a' && *path <= 'z')) ||
        path[1] != ':' || (path[2] != '/' && path[2] != '\\') ||
        strchr(path, '"') || !MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS,
                                                 path, -1, dst, MAX_PATH)) return 0;
    for (; *dst; ++dst) if (*dst == '/') *dst = '\\';
    return 1;
}
static int nt_spawn(NtPty *pty, const char *dir, const char *program, int rows, int cols) {
    WCHAR root[MAX_PATH], exe[MAX_PATH], line[MAX_PATH + 2];
    if (!nt_drive_path(dir, root) || !nt_drive_path(program, exe)) return 0;
    DWORD attrs = GetFileAttributesW(root);
    if (attrs == INVALID_FILE_ATTRIBUTES || !(attrs & FILE_ATTRIBUTE_DIRECTORY) ||
        (attrs & FILE_ATTRIBUTE_REPARSE_POINT)) return 0;
    wcscpy(line, L"\"");
    wcscat(line, exe);
    wcscat(line, L"\"");
    int slot = 1;
    while (slot <= 17 && nc_processes[slot].process) ++slot;
    if (slot > 17 || nc_win_create(slot, exe, line, root, 0, 1, rows, cols) < 0) return 0;
    pty->slot = slot;
    return 1;
}
static void nt_stop(NtPty *p) {
    if (p->slot) nc_win_wait(p->slot, 1);
    p->slot = 0;
}
static int nt_read(NtPty *p, unsigned char *dst, int n) {
    return nc_win_read(p->slot, (char *)dst, n);
}
static int nt_write(NtPty *p, const unsigned char *src, int n) {
    return nc_win_write(p->slot, (const char *)src, n);
}
static int nt_resize(NtPty *p, int rows, int cols) {
    return nc_win_size(p->slot, rows, cols) == 0;
}
#else
#include <signal.h>
#include <sys/ioctl.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <termios.h>
#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#ifdef __linux__
#include <sys/prctl.h>
#include <sys/syscall.h>
#endif

typedef struct { pid_t pid; int fd; } NtPty;

static const char *nt_program(void) {
    return getenv("LMX_SHARE_PROGRAM");
}
static int nt_size(int fd, int rows, int cols) {
    struct winsize sz = {0};
    sz.ws_row = (unsigned short) rows;
    sz.ws_col = (unsigned short) cols;
    return ioctl(fd, TIOCSWINSZ, &sz) == 0;
}
static int nt_resize(NtPty *p, int rows, int cols) {
    return nt_size(p->fd, rows, cols);
}
static void nt_stop(NtPty *p) {
    if (p->pid <= 0) return;
    close(p->fd);
    /* Reap exactly our own session leader. */
    int rc;
    do { rc = waitpid(p->pid, NULL, WNOHANG); } while (rc < 0 && errno == EINTR);
    if (!rc) {
        kill(-p->pid, SIGKILL);
        while (waitpid(p->pid, NULL, 0) < 0 && errno == EINTR) {}
    }
    p->pid = 0;
}
static void nt_child_error(int fd) {
    while (write(fd, "E", 1) < 0 && errno == EINTR) {}
    _exit(127);
}
static int nt_spawn(NtPty *pty, const char *dir, const char *program, int rows, int cols) {
    struct stat st;
    int master = -1, slave = -1, cwd = -1, ready[2] = {-1, -1};
    long maxfd = sysconf(_SC_OPEN_MAX);
    if (*dir != '/' || *program != '/' || maxfd < 4 || stat(program, &st) ||
        !S_ISREG(st.st_mode) || (st.st_mode & (S_ISUID | S_ISGID))) return 0;
    if ((cwd = open(dir, O_RDONLY | O_DIRECTORY | O_CLOEXEC | O_NOFOLLOW)) < 3 ||
        pipe(ready) || ready[0] < 3 ||
        (master = posix_openpt(O_RDWR | O_NOCTTY | O_NONBLOCK)) < 3 ||
        fcntl(master, F_SETFD, FD_CLOEXEC) || grantpt(master) || unlockpt(master))
        goto fail;
    char *path = ptsname(master);
    if (!path || (slave = open(path, O_RDWR | O_NOCTTY)) < 3 ||
        !nt_size(slave, rows, cols)) goto fail;
#ifdef __linux__
    pid_t owner = getpid();
#endif
    pid_t pid = fork();
    if (pid < 0) goto fail;
    if (!pid) {
        char *argv[] = {(char *)program, NULL};
        char *env[] = {"TERM=xterm-256color", "PATH=/usr/bin:/bin", "LANG=C.UTF-8", NULL};
#ifdef __linux__
        if (prctl(PR_SET_PDEATHSIG, SIGKILL, 0, 0, 0) || getppid() != owner ||
            prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) nt_child_error(ready[1]);
#endif
        if (setsid() < 0 || ioctl(slave, TIOCSCTTY, 0) || fchdir(cwd) ||
            dup2(slave, 0) < 0 || dup2(slave, 1) < 0 || dup2(slave, 2) < 0 ||
            dup2(ready[1], 3) < 0) nt_child_error(ready[1]);
        if (fcntl(3, F_SETFD, FD_CLOEXEC)) nt_child_error(3);
        /* Close all owner descriptors, including listeners and journal locks.
           Descriptor 3 signals a failed exec and closes on success. */
#ifdef SYS_close_range
        if (syscall(SYS_close_range, 4U, ~0U, 0U) != 0)
#endif
            for (long i = 4; i < maxfd; ++i) close((int)i);
        signal(SIGPIPE, SIG_DFL);
        signal(SIGINT, SIG_DFL);
        signal(SIGTERM, SIG_DFL);
        signal(SIGHUP, SIG_DFL);
        signal(SIGQUIT, SIG_DFL);
        signal(SIGTSTP, SIG_DFL);
        execve(program, argv, env);
        nt_child_error(3);
    }
    close(cwd);
    close(slave);
    close(ready[1]);
    char error;
    int n;
    do { n = (int)read(ready[0], &error, 1); } while (n < 0 && errno == EINTR);
    close(ready[0]);
    if (n != 0) {
        if (n < 0) kill(pid, SIGKILL);
        while (waitpid(pid, NULL, 0) < 0 && errno == EINTR) {}
        close(master);
        return 0;
    }
    pty->fd = master;
    pty->pid = pid;
    return 1;
fail:
    if (master >= 0) close(master);
    if (slave >= 0) close(slave);
    if (cwd >= 0) close(cwd);
    if (ready[0] >= 0) close(ready[0]);
    if (ready[1] >= 0) close(ready[1]);
    return 0;
}
static int nt_read(NtPty *p, unsigned char *dst, int n) {
    int rc = (int)read(p->fd, dst, (size_t)n);
    if (rc > 0) return rc;
    if (rc < 0 && (errno == EINTR || errno == EAGAIN || errno == EWOULDBLOCK)) return 0;
    return -1;
}
static int nt_write(NtPty *p, const unsigned char *src, int n) {
    int rc = (int)write(p->fd, src, (size_t)n);
    if (rc < 0 && (errno == EINTR || errno == EAGAIN || errno == EWOULDBLOCK)) return 0;
    return rc;
}
#endif
#endif
