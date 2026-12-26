/* lmx-dev/libraries/process/process.c (helper, 26 December 2026): the C core of process.command\run for Linux, macOS (POSIX) and Windows.
   The design Opus accepted: the arguments and the environment come packed by process.lm2, once; no shell line; the output of each stream
   comes back as one block, read until the stream closes; an optional limit in bytes ends the child with the status "too much output"; the
   time limit ends the whole group (POSIX: the process group; Windows: a job object with KILL_ON_JOB_CLOSE, so the tree goes too); stdin is
   the given input, then closed, or the null device. The stderr is its own block.

   The packed texts (made by process.lm2):  argv: argc items, each NUL-terminated, one after the other;
                                            env:  envc pairs NAME, VALUE (2 * envc items, each NUL-terminated);
                                            unset: unsetc items NAME (each NUL-terminated).
   A set name with an empty value is set empty; a name in unset is taken away from the inherited environment.
   Result status: 1 exited (code), 2 ended by a signal (code = its number; POSIX only), 3 timed out (ended), 4 too much output (ended),
   5 not started (reason: the system's words). The blocks are malloc'd: lmx_command_free frees them.
   Return: 0 the result is filled (any status); -1 the call itself failed (no memory, a bad name); r->reason says why. */

#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <signal.h>

#define LMX_CMD_EXITED 1
#define LMX_CMD_SIGNALLED 2
#define LMX_CMD_TIMED_OUT 3
#define LMX_CMD_TOO_MUCH 4
#define LMX_CMD_NOT_STARTED 5

typedef struct lmx_command_spec {
    size_t argc;
    const char *argv;
    size_t argv_len;
    size_t envc;
    const char *env;
    size_t env_len;
    size_t unsetc;
    const char *unset;
    size_t unset_len;
    const char *folder;      /* NULL: the caller's working folder */
    const char *input;
    size_t input_len;
    int has_input;           /* 0: the child's stdin is the null device */
    size_t timeout_ms;       /* 0: no time limit */
    size_t limit;            /* 0: no limit on a stream; else the most bytes kept of each stream, and beyond it the status is too much output */
} lmx_command_spec;

typedef struct lmx_command_result {
    int status;
    int code;
    char *out;
    size_t out_len;
    char *err;
    size_t err_len;
    char reason[512];
} lmx_command_result;

/* one stream's bytes, grown by blocks */
typedef struct lmx_block {
    char *data;
    size_t len;
    size_t cap;
} lmx_block;

static int block_reserve(lmx_block *b, size_t more) {
    size_t want;
    char *p;
    if (b->len + more <= b->cap) return 0;
    want = b->cap ? b->cap : 65536;
    while (want < b->len + more) {
        if (want > ((size_t)-1) / 2) return -1;
        want *= 2;
    }
    p = realloc(b->data, want);
    if (!p) return -1;
    b->data = p;
    b->cap = want;
    return 0;
}

static void block_free(lmx_block *b) {
    free(b->data);
    b->data = NULL;
    b->len = b->cap = 0;
}

/* the packed items of a buffer: n items, each NUL-terminated; items[i] points into the buffer */
static int unpack_items(const char *p, size_t len, size_t n, const char **items) {
    size_t i, at = 0;
    for (i = 0; i < n; ++i) {
        if (at >= len) return -1;
        items[i] = p + at;
        while (at < len && p[at]) ++at;
        if (at >= len) return -1;
        ++at;
    }
    return 0;
}

static void set_reason(lmx_command_result *r, const char *what, const char *detail) {
    snprintf(r->reason, sizeof r->reason, "%s: %s", what, detail ? detail : "no detail");
}

void lmx_command_free(lmx_command_result *r) {
    free(r->out);
    free(r->err);
    r->out = r->err = NULL;
    r->out_len = r->err_len = 0;
}

static int name_is(const char *entry, size_t nlen, const char *name) {
    return strlen(name) == nlen && memcmp(entry, name, nlen) == 0;
}

static int names_ok(size_t n, const char **names) {
    size_t i;
    for (i = 0; i < n; ++i) if (!names[i][0] || strchr(names[i], '=')) return 0;
    return 1;
}

#if !defined(_WIN32)

#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <signal.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>
#if defined(__APPLE__)
#include <crt_externs.h>
#define LMX_ENVIRON (*_NSGetEnviron())
#else
extern char **environ;
#define LMX_ENVIRON environ
#endif

static double mono_ms(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec * 1000.0 + (double)ts.tv_nsec / 1000000.0;
}

/* the whole group: the child leads it (setpgid in both the child and the parent) */
static void kill_group(pid_t pid) {
    kill(-pid, SIGKILL);
    kill(pid, SIGKILL);
}

static void close_fd(int *fd) {
    if (*fd >= 0) close(*fd);
    *fd = -1;
}

/* a pipe whose two ends close on exec: the child keeps only the ends it is given as 0, 1 and 2, so the input's end closes at the child's exit */
static int make_pipe(int fd[2]) {
    if (pipe(fd)) return -1;
    fcntl(fd[0], F_SETFD, FD_CLOEXEC);
    fcntl(fd[1], F_SETFD, FD_CLOEXEC);
    return 0;
}

/* the file of argv[0]: with a slash it is run as given; a bare name is searched in the PATH of the child's environment */
static void exec_search(const char *file, char *const argv[], char *const envp[], const char *path) {
    char buf[4096];
    const char *p = path;
    int last = ENOENT;
    if (strchr(file, '/')) {
        execve(file, argv, envp);
        return;
    }
    for (;;) {
        const char *end = strchr(p, ':');
        size_t dlen = end ? (size_t)(end - p) : strlen(p);
        size_t flen = strlen(file);
        if (dlen + 1 + flen + 1 <= sizeof buf) {
            if (dlen == 0) {
                memcpy(buf, file, flen + 1);
            } else {
                memcpy(buf, p, dlen);
                buf[dlen] = '/';
                memcpy(buf + dlen + 1, file, flen + 1);
            }
            execve(buf, argv, envp);
            if (errno != ENOENT && errno != ENOTDIR && errno != EACCES) return;
            last = errno;
        }
        if (!end) break;
        p = end + 1;
    }
    errno = last;
}

int lmx_command_run(const lmx_command_spec *s, lmx_command_result *r) {
    const char **argv_items = NULL, **env_items = NULL, **unset_items = NULL;
    char **envp = NULL, **owned = NULL;
    char *out_owned = NULL;
    size_t i, nenv = 0, nown = 0, ninherit = 0;
    int in_pipe[2] = {-1, -1}, out_pipe[2] = {-1, -1}, err_pipe[2] = {-1, -1}, st_pipe[2] = {-1, -1};
    int in_child = -1, status_set = 0, rc = -1, e;
    lmx_block out = {NULL, 0, 0}, err = {NULL, 0, 0};
    size_t in_off = 0;
    pid_t pid = -1;
    int waited = 0, wst = 0;
    double deadline = 0;
    struct sigaction sa, old_pipe;
    const char *path;
    char *const *ep;

    memset(r, 0, sizeof *r);
    r->status = LMX_CMD_NOT_STARTED;
    if (s->argc == 0) { set_reason(r, "not started", "no program"); return 0; }
    argv_items = malloc(sizeof(char *) * (s->argc + 1));
    env_items = malloc(sizeof(char *) * (2 * s->envc + 1));
    unset_items = malloc(sizeof(char *) * (s->unsetc + 1));
    if (!argv_items || !env_items || !unset_items) { set_reason(r, "call", "no memory"); goto done_all; }
    if (unpack_items(s->argv, s->argv_len, s->argc, argv_items) ||
        unpack_items(s->env, s->env_len, 2 * s->envc, env_items) ||
        unpack_items(s->unset, s->unset_len, s->unsetc, unset_items) ||
        !names_ok(s->envc, env_items) || !names_ok(s->unsetc, unset_items)) {
        set_reason(r, "call", "the packed texts are not as made");
        goto done_all;
    }
    argv_items[s->argc] = NULL;   /* execve reads the argument list up to this NULL */
    for (i = 0; i < s->envc; ++i) if (!env_items[2 * i][0] || strchr(env_items[2 * i], '=')) { set_reason(r, "call", "a name of the environment is bad"); goto done_all; }
    /* the environment of the child: the inherited one without the names set or unset, then the names set */
    for (ep = LMX_ENVIRON; ep && *ep; ++ep) ++ninherit;
    envp = malloc(sizeof(char *) * (ninherit + s->envc + 1));
    owned = malloc(sizeof(char *) * (s->envc + 1));
    if (!envp || !owned) { set_reason(r, "call", "no memory"); goto done_all; }
    for (ep = LMX_ENVIRON; ep && *ep; ++ep) {
        size_t nlen = strcspn(*ep, "=");
        int drop = 0;
        for (i = 0; i < s->envc && !drop; ++i) drop = name_is(*ep, nlen, env_items[2 * i]);
        for (i = 0; i < s->unsetc && !drop; ++i) drop = name_is(*ep, nlen, unset_items[i]);
        if (!drop) envp[nenv++] = (char *)*ep;
    }
    for (i = 0; i < s->envc; ++i) {
        size_t nl = strlen(env_items[2 * i]), vl = strlen(env_items[2 * i + 1]);
        char *one = malloc(nl + 1 + vl + 1);
        if (!one) { set_reason(r, "call", "no memory"); goto done_all; }
        memcpy(one, env_items[2 * i], nl);
        one[nl] = '=';
        memcpy(one + nl + 1, env_items[2 * i + 1], vl + 1);
        owned[nown++] = one;
        envp[nenv++] = one;
    }
    envp[nenv] = NULL;
    path = "/usr/bin:/bin";
    for (ep = envp; *ep; ++ep) if (strncmp(*ep, "PATH=", 5) == 0) { path = *ep + 5; break; }
    if (s->has_input && make_pipe(in_pipe)) { set_reason(r, "not started", strerror(errno)); goto done_all; }
    if (make_pipe(out_pipe) || make_pipe(err_pipe) || make_pipe(st_pipe)) { set_reason(r, "not started", strerror(errno)); goto done_pipes; }
    if (!s->has_input) {
        in_child = open("/dev/null", O_RDONLY | O_CLOEXEC);
        if (in_child < 0) { set_reason(r, "not started", strerror(errno)); goto done_pipes; }
    } else {
        in_child = in_pipe[0];
    }
    /* the status pipe: CLOEXEC on both ends; a failed exec writes its errno, a successful one closes it */
    fcntl(st_pipe[0], F_SETFD, FD_CLOEXEC);
    fcntl(st_pipe[1], F_SETFD, FD_CLOEXEC);
    /* a child that writes to a closed pipe must not kill this process; the child gets the default again */
    memset(&sa, 0, sizeof sa);
    sa.sa_handler = SIG_IGN;
    sigemptyset(&sa.sa_mask);
    sigaction(SIGPIPE, &sa, &old_pipe);
    status_set = 0;
    pid = fork();
    if (pid < 0) {
        set_reason(r, "not started", strerror(errno));
        goto restore_and_done;
    }
    if (pid == 0) {
        int a, b, c;
        struct sigaction dfl;
        int child_err;
        setpgid(0, 0);
        memset(&dfl, 0, sizeof dfl);
        dfl.sa_handler = SIG_DFL;
        sigaction(SIGPIPE, &dfl, NULL);
        if (s->folder && chdir(s->folder) != 0) {
            child_err = errno;
            if (write(st_pipe[1], &child_err, sizeof child_err) < 0) { /* the parent reads the close below */ }
            _exit(127);
        }
        a = fcntl(in_child, F_DUPFD_CLOEXEC, 3);
        b = fcntl(out_pipe[1], F_DUPFD_CLOEXEC, 3);
        c = fcntl(err_pipe[1], F_DUPFD_CLOEXEC, 3);
        if (a < 0 || b < 0 || c < 0) {
            child_err = errno;
            if (write(st_pipe[1], &child_err, sizeof child_err) < 0) { /* as above */ }
            _exit(127);
        }
        dup2(a, 0);
        dup2(b, 1);
        dup2(c, 2);
        exec_search(argv_items[0], (char *const *)argv_items, envp, path);
        child_err = errno;
        if (write(st_pipe[1], &child_err, sizeof child_err) < 0) { /* as above */ }
        _exit(127);
    }
    setpgid(pid, pid);
    close_fd(&out_pipe[1]);
    close_fd(&err_pipe[1]);
    close_fd(&st_pipe[1]);
    if (s->has_input) close_fd(&in_pipe[0]); else close_fd(&in_child);
    /* the exec's verdict: data on the status pipe means the child could not start */
    {
        int got = 0;
        ssize_t n;
        do n = read(st_pipe[0], &e, sizeof e); while (n < 0 && errno == EINTR);
        if (n == (ssize_t)sizeof e) got = 1;
        close_fd(&st_pipe[0]);
        if (got) {
            do wst = 0; while (waitpid(pid, &wst, 0) < 0 && errno == EINTR);
            waited = 1;
            set_reason(r, "not started", strerror(e));
            status_set = 1;
            r->status = LMX_CMD_NOT_STARTED;
            goto restore_and_done;
        }
    }
    fcntl(out_pipe[0], F_SETFL, fcntl(out_pipe[0], F_GETFL) | O_NONBLOCK);
    fcntl(err_pipe[0], F_SETFL, fcntl(err_pipe[0], F_GETFL) | O_NONBLOCK);
    if (s->has_input) fcntl(in_pipe[1], F_SETFL, fcntl(in_pipe[1], F_GETFL) | O_NONBLOCK);
    if (s->timeout_ms) deadline = mono_ms() + (double)s->timeout_ms;
    {
        int out_open = 1, err_open = 1;
        int in_open = s->has_input ? 1 : 0;
        if (s->has_input && s->input_len == 0) { close_fd(&in_pipe[1]); in_open = 0; }
        while (out_open || err_open || in_open) {
            struct pollfd pf[3];
            nfds_t np = 0;
            int io = -1, ie = -1, ii = -1, pr;
            int wait_ms = -1;
            if (deadline) {
                double left = deadline - mono_ms();
                if (left <= 0) { kill_group(pid); status_set = 1; r->status = LMX_CMD_TIMED_OUT; set_reason(r, "timed out", "the child was ended at the time limit"); break; }
                wait_ms = (int)left + 1;
            }
            if (out_open) { pf[np].fd = out_pipe[0]; pf[np].events = POLLIN; io = (int)np++; }
            if (err_open) { pf[np].fd = err_pipe[0]; pf[np].events = POLLIN; ie = (int)np++; }
            if (in_open) { pf[np].fd = in_pipe[1]; pf[np].events = POLLOUT; ii = (int)np++; }
            pr = poll(pf, np, wait_ms);
            if (pr < 0) { if (errno == EINTR) continue; set_reason(r, "call", strerror(errno)); kill_group(pid); status_set = 1; r->status = LMX_CMD_NOT_STARTED; break; }
            if (pr == 0) continue;
            if (io >= 0 && pf[io].revents) {
                char chunk[65536];
                ssize_t n = read(out_pipe[0], chunk, sizeof chunk);
                if (n > 0) {
                    size_t take = (size_t)n;
                    if (s->limit && out.len + take > s->limit) take = s->limit - out.len;
                    if (block_reserve(&out, take)) { set_reason(r, "call", "no memory"); kill_group(pid); status_set = 1; r->status = LMX_CMD_NOT_STARTED; break; }
                    memcpy(out.data + out.len, chunk, take);
                    out.len += take;
                    if (s->limit && (size_t)n > take) {
                        kill_group(pid); status_set = 1; r->status = LMX_CMD_TOO_MUCH;
                        set_reason(r, "too much output", "stdout was over the limit; the child was ended");
                        break;
                    }
                } else if (n == 0 || (errno != EAGAIN && errno != EINTR)) {
                    out_open = 0;
                }
            }
            if (ie >= 0 && pf[ie].revents) {
                char chunk[65536];
                ssize_t n = read(err_pipe[0], chunk, sizeof chunk);
                if (n > 0) {
                    size_t take = (size_t)n;
                    if (s->limit && err.len + take > s->limit) take = s->limit - err.len;
                    if (block_reserve(&err, take)) { set_reason(r, "call", "no memory"); kill_group(pid); status_set = 1; r->status = LMX_CMD_NOT_STARTED; break; }
                    memcpy(err.data + err.len, chunk, take);
                    err.len += take;
                    if (s->limit && (size_t)n > take) {
                        kill_group(pid); status_set = 1; r->status = LMX_CMD_TOO_MUCH;
                        set_reason(r, "too much output", "stderr was over the limit; the child was ended");
                        break;
                    }
                } else if (n == 0 || (errno != EAGAIN && errno != EINTR)) {
                    err_open = 0;
                }
            }
            if (ii >= 0 && pf[ii].revents) {
                if (pf[ii].revents & (POLLERR | POLLHUP)) {
                    close_fd(&in_pipe[1]);
                    in_open = 0;
                } else {
                    ssize_t w = write(in_pipe[1], s->input + in_off, s->input_len - in_off);
                    if (w > 0) in_off += (size_t)w;
                    if (w < 0 && errno != EAGAIN && errno != EINTR) { close_fd(&in_pipe[1]); in_open = 0; }
                    if (in_off >= s->input_len && in_open) { close_fd(&in_pipe[1]); in_open = 0; }
                }
            }
        }
    }
    /* the child's end: the pipes are closed; the child is waited for, and ended at the time limit if it is still there */
    if (!status_set || r->status != LMX_CMD_TIMED_OUT) {
        for (;;) {
            pid_t got = waitpid(pid, &wst, WNOHANG);
            if (got == pid) { waited = 1; break; }
            if (got < 0 && errno != EINTR) { waited = 1; wst = 0; break; }
            if (deadline && mono_ms() >= deadline) {
                kill_group(pid);
                if (!status_set) { status_set = 1; r->status = LMX_CMD_TIMED_OUT; set_reason(r, "timed out", "the child was ended at the time limit"); }
                do got = waitpid(pid, &wst, 0); while (got < 0 && errno == EINTR);
                waited = 1;
                break;
            }
            {
                struct timespec ts = {0, 1000000};
                nanosleep(&ts, NULL);
            }
        }
    } else {
        do wst = 0; while (waitpid(pid, &wst, 0) < 0 && errno == EINTR);
        waited = 1;
    }
    if (!status_set) {
        if (WIFEXITED(wst)) { r->status = LMX_CMD_EXITED; r->code = WEXITSTATUS(wst); }
        else if (WIFSIGNALED(wst)) { r->status = LMX_CMD_SIGNALLED; r->code = WTERMSIG(wst); }
        else { r->status = LMX_CMD_EXITED; r->code = wst; }
    }
    (void)waited;
    (void)ninherit;
    (void)out_owned;
    r->out = out.data;
    r->out_len = out.len;
    r->err = err.data;
    r->err_len = err.len;
    out.data = err.data = NULL;
    rc = 0;
restore_and_done:
    sigaction(SIGPIPE, &old_pipe, NULL);
done_pipes:
    close_fd(&in_pipe[0]);
    close_fd(&in_pipe[1]);
    close_fd(&out_pipe[0]);
    close_fd(&out_pipe[1]);
    close_fd(&err_pipe[0]);
    close_fd(&err_pipe[1]);
    close_fd(&st_pipe[0]);
    close_fd(&st_pipe[1]);
    if (!s->has_input) close_fd(&in_child);
done_all:
    /* a start the system refused is a result (status 5, return 0); a bad call is -1 */
    if (rc != 0 && strncmp(r->reason, "not started", 11) == 0) rc = 0;
    if (r->status == LMX_CMD_NOT_STARTED && rc != 0 && !r->reason[0]) set_reason(r, "call", "failed");
    for (i = 0; i < nown; ++i) free(owned[i]);
    free(owned);
    free(envp);
    free(argv_items);
    free(env_items);
    free(unset_items);
    block_free(&out);
    block_free(&err);
    return rc;
}

#else /* _WIN32 */

#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <wchar.h>

/* the flags and the attribute that the headers of the older toolchains lack */
#ifndef EXTENDED_STARTUPINFO_PRESENT
#define EXTENDED_STARTUPINFO_PRESENT 0x00080000
#endif
#ifndef PROC_THREAD_ATTRIBUTE_HANDLE_LIST
#define PROC_THREAD_ATTRIBUTE_HANDLE_LIST 0x00020002
#endif

/* the startup record with the attribute list, laid out as STARTUPINFOEXW is (the cross compiler's headers may lack the name), and the three
   attribute functions, taken from kernel32 by name (as the commander's port does) */
typedef struct lmx_startup_ex {
    STARTUPINFOW StartupInfo;
    void *lpAttributeList;
} lmx_startup_ex;
typedef BOOL (WINAPI *lmx_attr_init_fn)(void *, DWORD, DWORD, SIZE_T *);
typedef BOOL (WINAPI *lmx_attr_update_fn)(void *, DWORD, size_t, void *, SIZE_T, void *, SIZE_T *);
typedef void (WINAPI *lmx_attr_delete_fn)(void *);

/* the names of the environment compare without case for their ASCII letters, which is what the names are */
static int wcsn_ieq(const WCHAR *a, const WCHAR *b, size_t n) {
    size_t i;
    for (i = 0; i < n; ++i) {
        WCHAR x = a[i], y = b[i];
        if (x >= L'A' && x <= L'Z') x = (WCHAR)(x + 32);
        if (y >= L'A' && y <= L'Z') y = (WCHAR)(y + 32);
        if (x != y) return 0;
    }
    return 1;
}

/* the job object functions, taken from kernel32 by name (the cross compiler's import library lacks them; the commander's port does the same) */
typedef HANDLE (WINAPI *lmx_job_create_fn)(void *, const WCHAR *);
typedef BOOL (WINAPI *lmx_job_set_fn)(HANDLE, int, void *, DWORD);
typedef BOOL (WINAPI *lmx_job_assign_fn)(HANDLE, HANDLE);
typedef BOOL (WINAPI *lmx_job_terminate_fn)(HANDLE, UINT);
static lmx_job_create_fn g_create_job;
static lmx_job_set_fn g_set_job;
static lmx_job_assign_fn g_assign_job;
static lmx_job_terminate_fn g_terminate_job;
static int g_job_ready;

static void fetch_job_fns(void) {
    HMODULE k = GetModuleHandleW(L"kernel32.dll");
    g_create_job = (lmx_job_create_fn)GetProcAddress(k, "CreateJobObjectW");
    g_set_job = (lmx_job_set_fn)GetProcAddress(k, "SetInformationJobObject");
    g_assign_job = (lmx_job_assign_fn)GetProcAddress(k, "AssignProcessToJobObject");
    g_terminate_job = (lmx_job_terminate_fn)GetProcAddress(k, "TerminateJobObject");
    g_job_ready = g_create_job && g_set_job && g_assign_job && g_terminate_job;
}

/* the time left of a wait that started at start (GetTickCount counts from boot and wraps; the difference is unsigned, so the wrap is harmless) */
static DWORD win_wait_left(DWORD start, DWORD timeout_ms) {
    DWORD elapsed = GetTickCount() - start;
    return elapsed >= timeout_ms ? 0 : timeout_ms - elapsed;
}

typedef struct wbuf {
    WCHAR *p;
    size_t n, cap;
} wbuf;

static int wb_put(wbuf *b, WCHAR c) {
    if (b->n + 2 > b->cap) {
        size_t nc = b->cap ? b->cap * 2 : 512;
        WCHAR *q = realloc(b->p, nc * sizeof(WCHAR));
        if (!q) return -1;
        b->p = q;
        b->cap = nc;
    }
    b->p[b->n++] = c;
    b->p[b->n] = 0;
    return 0;
}

static WCHAR *to_wide(const char *s) {
    int need = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, s, -1, NULL, 0);
    WCHAR *w;
    if (need <= 0) return NULL;
    w = malloc(sizeof(WCHAR) * need);
    if (!w) return NULL;
    if (!MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, s, -1, w, need)) { free(w); return NULL; }
    return w;
}

/* one argument, quoted by the rules CommandLineToArgvW reads back */
static int wb_arg(wbuf *b, const WCHAR *a, int first) {
    int quote = (*a == 0);
    const WCHAR *q;
    int i;
    for (q = a; *q; ++q) if (*q == L' ' || *q == L'\t' || *q == L'"') quote = 1;
    if (!first && wb_put(b, L' ')) return -1;
    if (!quote) {
        for (q = a; *q; ++q) if (wb_put(b, *q)) return -1;
        return 0;
    }
    if (wb_put(b, L'"')) return -1;
    for (q = a;; ++q) {
        int nbs = 0;
        while (*q == L'\\') { ++nbs; ++q; }
        if (!*q) {
            for (i = 0; i < nbs * 2; ++i) if (wb_put(b, L'\\')) return -1;
            break;
        }
        if (*q == L'"') {
            for (i = 0; i < nbs * 2 + 1; ++i) if (wb_put(b, L'\\')) return -1;
            if (wb_put(b, L'"')) return -1;
        } else {
            for (i = 0; i < nbs; ++i) if (wb_put(b, L'\\')) return -1;
            if (wb_put(b, *q)) return -1;
        }
    }
    return wb_put(b, L'"');
}

static void win_reason(lmx_command_result *r, const char *what, DWORD err) {
    WCHAR text[256];
    char utf8[400];
    DWORD n = FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS, NULL, err, 0, text, 256, NULL);
    if (!n || !WideCharToMultiByte(CP_UTF8, 0, text, -1, utf8, sizeof utf8, NULL, NULL)) strcpy(utf8, "the system gave no words");
    snprintf(r->reason, sizeof r->reason, "%s: %s (error %lu)", what, utf8, (unsigned long)err);
}

/* a folder of PATH is absolute when it is a drive path (X:\ or X:/) or starts with a slash or a backslash (a rooted or a UNC path); a
   relative folder is one of the current folder, which the search never looks in */
static int win_abs_folder(const WCHAR *a, size_t n) {
    if (n >= 3 && ((a[0] >= L'A' && a[0] <= L'Z') || (a[0] >= L'a' && a[0] <= L'z')) && a[1] == L':' && (a[2] == L'\\' || a[2] == L'/')) return 1;
    return n >= 1 && (a[0] == L'\\' || a[0] == L'/');
}

/* 1 when the path names a file: it exists and is not a folder */
static int win_is_file(const WCHAR *path) {
    DWORD attr = GetFileAttributesW(path);
    return attr != INVALID_FILE_ATTRIBUTES && !(attr & FILE_ATTRIBUTE_DIRECTORY);
}

/* The program's full path. CreateProcessW with no application name searches the current folder first, so a bare name (no backslash,
   slash or colon) is looked for here, on PATH, folder by folder in the order of PATH: DIR\name.exe, then DIR\name. The quotes of the PATH
   text are dropped; an empty folder and a relative one are skipped. The PATH is this process's, which CreateProcess itself reads.
   Returns 0 with *app the malloc'd full path (*app is NULL when the name is not bare: it is then used as it is); 1 when the program is not
   on PATH; -1 when memory runs out. */
static int win_program_path(const char *name, WCHAR **app) {
    WCHAR *wname = NULL, *pathv = NULL, *cand = NULL, *a, *b, *dst, *src;
    size_t dl, nl;
    DWORD got;
    int rc = 1;
    *app = NULL;
    if (strchr(name, '\\') || strchr(name, '/') || strchr(name, ':')) return 0;
    if (!name[0]) return 1;
    wname = to_wide(name);
    pathv = malloc(sizeof(WCHAR) * 32768);
    if (!wname || !pathv) { free(wname); free(pathv); return -1; }
    got = GetEnvironmentVariableW(L"PATH", pathv, 32768);
    if (!got || got >= 32768) { free(wname); free(pathv); return 1; }
    for (src = dst = pathv; *src; ++src) if (*src != L'"') *dst++ = *src;
    *dst = 0;
    nl = wcslen(wname);
    cand = malloc(sizeof(WCHAR) * (32768 + nl + 8));
    if (!cand) { free(wname); free(pathv); return -1; }
    for (a = pathv; ; a = b + 1) {
        for (b = a; *b && *b != L';'; ++b) {}
        dl = (size_t)(b - a);
        if (dl && win_abs_folder(a, dl)) {
            size_t k;
            for (k = 0; k < dl; ++k) cand[k] = a[k];
            if (cand[dl - 1] != L'\\' && cand[dl - 1] != L'/') cand[dl++] = L'\\';
            wcscpy(cand + dl, wname);
            wcscat(cand, L".exe");
            if (win_is_file(cand)) { rc = 0; break; }
            wcscpy(cand + dl, wname);
            if (win_is_file(cand)) { rc = 0; break; }
        }
        if (!*b) break;
    }
    if (rc == 0) { *app = cand; cand = NULL; }
    free(cand);
    free(wname);
    free(pathv);
    return rc;
}

/* the environment block of the child: the inherited names but those set or unset, then the names set (wide, double-NUL ended) */
static WCHAR *win_env_block(size_t envc, WCHAR **sn, WCHAR **sv, size_t unsetc, WCHAR **un) {
    WCHAR *inherited = GetEnvironmentStringsW(), *row;
    wbuf b = {NULL, 0, 0};
    size_t i;
    int ok = 1;
    if (!inherited) return NULL;
    for (row = inherited; *row; row += wcslen(row) + 1) {
        const WCHAR *eq = wcschr(row + 1, L'=');
        size_t nlen = eq ? (size_t)(eq - row) : wcslen(row);
        int drop = 0;
        for (i = 0; i < envc && !drop; ++i) drop = (wcslen(sn[i]) == nlen && wcsn_ieq(row, sn[i], nlen));
        for (i = 0; i < unsetc && !drop; ++i) drop = (wcslen(un[i]) == nlen && wcsn_ieq(row, un[i], nlen));
        if (drop) continue;
        for (i = 0; i < wcslen(row) && ok; ++i) ok = (wb_put(&b, row[i]) == 0);
        if (ok) ok = (wb_put(&b, 0) == 0);
    }
    FreeEnvironmentStringsW(inherited);
    for (i = 0; i < envc && ok; ++i) {
        size_t k;
        for (k = 0; k < wcslen(sn[i]) && ok; ++k) ok = (wb_put(&b, sn[i][k]) == 0);
        if (ok) ok = (wb_put(&b, L'=') == 0);
        for (k = 0; k < wcslen(sv[i]) && ok; ++k) ok = (wb_put(&b, sv[i][k]) == 0);
        if (ok) ok = (wb_put(&b, 0) == 0);
    }
    if (ok) ok = (wb_put(&b, 0) == 0);
    if (!ok) { free(b.p); return NULL; }
    return b.p;
}

typedef struct win_reader {
    HANDLE h;
    lmx_block blk;
    size_t limit;
    HANDLE job;
    volatile LONG too_much;
} win_reader;

static DWORD WINAPI win_read_main(LPVOID arg) {
    win_reader *rd = (win_reader *)arg;
    for (;;) {
        DWORD got = 0;
        if (block_reserve(&rd->blk, 65536)) { rd->too_much = 0; break; }
        if (!ReadFile(rd->h, rd->blk.data + rd->blk.len, 65536, &got, NULL) || got == 0) break;
        if (rd->limit && rd->blk.len + got > rd->limit) {
            size_t take = rd->limit - rd->blk.len;
            rd->blk.len += take;
            rd->too_much = 1;
            g_terminate_job(rd->job, 4);
            break;
        }
        rd->blk.len += got;
    }
    return 0;
}

typedef struct win_writer {
    HANDLE h;
    const char *data;
    size_t len;
} win_writer;

static DWORD WINAPI win_write_main(LPVOID arg) {
    win_writer *w = (win_writer *)arg;
    size_t off = 0;
    while (off < w->len) {
        DWORD chunk = (DWORD)((w->len - off) > 65536 ? 65536 : (w->len - off)), put = 0;
        if (!WriteFile(w->h, w->data + off, chunk, &put, NULL)) break;
        off += put;
    }
    CloseHandle(w->h);
    return 0;
}

int lmx_command_run(const lmx_command_spec *s, lmx_command_result *r) {
    const char **argv_items = NULL, **env_items = NULL, **unset_items = NULL;
    WCHAR **sn = NULL, **sv = NULL, **un = NULL;
    WCHAR *cmdline = NULL, *envb = NULL, *folder = NULL, *app = NULL;
    wbuf cl = {NULL, 0, 0};
    HANDLE in_r = NULL, in_w = NULL, out_r = NULL, out_w = NULL, err_r = NULL, err_w = NULL, job = NULL;
    HANDLE threads[3] = {NULL, NULL, NULL};
    PROCESS_INFORMATION pi;
    lmx_startup_ex siex;
    SIZE_T attr_size = 0;
    void *attrs = NULL;
    lmx_attr_init_fn init_attr;
    lmx_attr_update_fn update_attr;
    lmx_attr_delete_fn delete_attr;
    HMODULE kernel = GetModuleHandleW(L"kernel32.dll");
    JOBOBJECT_EXTENDED_LIMIT_INFORMATION lim;
    SECURITY_ATTRIBUTES inherit = {sizeof(SECURITY_ATTRIBUTES), NULL, TRUE};
    win_reader out_rd, err_rd;
    win_writer wr;
    lmx_block dummy = {NULL, 0, 0};
    size_t i, nlines = 0;
    DWORD code = 0, wait_ms;
    int status_set = 0, rc = -1, nthreads = 0, started = 0;
    DWORD start_tick = 0;

    memset(r, 0, sizeof *r);
    init_attr = (lmx_attr_init_fn)GetProcAddress(kernel, "InitializeProcThreadAttributeList");
    update_attr = (lmx_attr_update_fn)GetProcAddress(kernel, "UpdateProcThreadAttribute");
    delete_attr = (lmx_attr_delete_fn)GetProcAddress(kernel, "DeleteProcThreadAttributeList");
    if (!init_attr || !update_attr || !delete_attr) {
        snprintf(r->reason, sizeof r->reason, "not started: the system has no process attribute lists");
        return 0;
    }
    memset(&pi, 0, sizeof pi);
    memset(&siex, 0, sizeof siex);
    memset(&out_rd, 0, sizeof out_rd);
    memset(&err_rd, 0, sizeof err_rd);
    r->status = LMX_CMD_NOT_STARTED;
    if (s->argc == 0) { snprintf(r->reason, sizeof r->reason, "not started: no program"); return 0; }
    argv_items = malloc(sizeof(char *) * (s->argc + 1));
    env_items = malloc(sizeof(char *) * (2 * s->envc + 1));
    unset_items = malloc(sizeof(char *) * (s->unsetc + 1));
    sn = calloc(s->envc + 1, sizeof(WCHAR *));
    sv = calloc(s->envc + 1, sizeof(WCHAR *));
    un = calloc(s->unsetc + 1, sizeof(WCHAR *));
    if (!argv_items || !env_items || !unset_items || !sn || !sv || !un) { snprintf(r->reason, sizeof r->reason, "call: no memory"); goto finish; }
    if (unpack_items(s->argv, s->argv_len, s->argc, argv_items) ||
        unpack_items(s->env, s->env_len, 2 * s->envc, env_items) ||
        unpack_items(s->unset, s->unset_len, s->unsetc, unset_items)) {
        snprintf(r->reason, sizeof r->reason, "call: the packed texts are not as made");
        goto finish;
    }
    for (i = 0; i < s->envc; ++i) {
        if (!env_items[2 * i][0] || strchr(env_items[2 * i], '=')) { snprintf(r->reason, sizeof r->reason, "call: a name of the environment is bad"); goto finish; }
        sn[i] = to_wide(env_items[2 * i]);
        sv[i] = to_wide(env_items[2 * i + 1]);
        if (!sn[i] || !sv[i]) { snprintf(r->reason, sizeof r->reason, "call: a text is not UTF-8"); goto finish; }
    }
    for (i = 0; i < s->unsetc; ++i) {
        if (!unset_items[i][0] || strchr(unset_items[i], '=')) { snprintf(r->reason, sizeof r->reason, "call: a name to unset is bad"); goto finish; }
        un[i] = to_wide(unset_items[i]);
        if (!un[i]) { snprintf(r->reason, sizeof r->reason, "call: a name is not UTF-8"); goto finish; }
    }
    /* the command line: each argument quoted for CommandLineToArgvW; the program is the first, looked for by CreateProcess */
    for (i = 0; i < s->argc; ++i) {
        WCHAR *a = to_wide(argv_items[i]);
        if (!a || wb_arg(&cl, a, i == 0)) { free(a); snprintf(r->reason, sizeof r->reason, "call: no memory or a text is not UTF-8"); goto finish; }
        free(a);
    }
    cmdline = cl.p;
    envb = win_env_block(s->envc, sn, sv, s->unsetc, un);
    if (!envb) { snprintf(r->reason, sizeof r->reason, "call: no memory for the environment"); goto finish; }
    if (s->folder) {
        folder = to_wide(s->folder);
        if (!folder) { snprintf(r->reason, sizeof r->reason, "call: the folder is not UTF-8"); goto finish; }
    }
    /* the pipes: the child's ends inherit, ours do not; the standard input is the null device when no input is given */
    if (!CreatePipe(&out_r, &out_w, &inherit, 0) || !CreatePipe(&err_r, &err_w, &inherit, 0)) { win_reason(r, "not started", GetLastError()); goto finish; }
    if (s->has_input) {
        if (!CreatePipe(&in_r, &in_w, &inherit, 0)) { win_reason(r, "not started", GetLastError()); goto finish; }
    } else {
        in_r = CreateFileW(L"NUL", GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, &inherit, OPEN_EXISTING, 0, NULL);
        if (in_r == INVALID_HANDLE_VALUE) { in_r = NULL; win_reason(r, "not started", GetLastError()); goto finish; }
    }
    SetHandleInformation(out_r, HANDLE_FLAG_INHERIT, 0);
    SetHandleInformation(err_r, HANDLE_FLAG_INHERIT, 0);
    if (in_w) SetHandleInformation(in_w, HANDLE_FLAG_INHERIT, 0);
    /* the job object: every process of the tree is in it, and closing it ends them all */
    if (!g_job_ready) fetch_job_fns();
    if (!g_job_ready) { snprintf(r->reason, sizeof r->reason, "not started: the system has no job objects"); goto finish; }
    job = g_create_job(NULL, NULL);
    if (!job) { win_reason(r, "not started", GetLastError()); goto finish; }
    memset(&lim, 0, sizeof lim);
    lim.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
    if (!g_set_job(job, JobObjectExtendedLimitInformation, &lim, sizeof lim)) { win_reason(r, "not started", GetLastError()); goto finish; }
    /* only the three child ends are inherited: a HANDLE_LIST attribute names them */
    init_attr(NULL, 1, 0, &attr_size);
    attrs = malloc(attr_size);
    if (!attrs || !init_attr(attrs, 1, 0, &attr_size)) { win_reason(r, "not started", GetLastError()); goto finish; }
    {
        HANDLE list[3];
        list[0] = in_r;
        list[1] = out_w;
        list[2] = err_w;
        if (!update_attr(attrs, 0, PROC_THREAD_ATTRIBUTE_HANDLE_LIST, list, sizeof list, NULL, NULL)) { win_reason(r, "not started", GetLastError()); goto finish; }
    }
    siex.StartupInfo.cb = sizeof siex;
    siex.StartupInfo.dwFlags = STARTF_USESTDHANDLES;
    siex.StartupInfo.hStdInput = in_r;
    siex.StartupInfo.hStdOutput = out_w;
    siex.StartupInfo.hStdError = err_w;
    siex.lpAttributeList = attrs;
    /* the program: a bare name is looked for on PATH (win_program_path); a name that is not there fails the start as a refused CreateProcessW does */
    {
        int found = win_program_path(argv_items[0], &app);
        if (found < 0) { snprintf(r->reason, sizeof r->reason, "call: no memory"); goto finish; }
        if (found > 0) { win_reason(r, "not started", ERROR_FILE_NOT_FOUND); goto finish; }
    }
    /* suspended until the job holds it: the tree of the child is then in the job from its first instruction */
    if (!CreateProcessW(app, cmdline, NULL, NULL, TRUE,
                        CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT | CREATE_NO_WINDOW | EXTENDED_STARTUPINFO_PRESENT,
                        envb, folder, &siex.StartupInfo, &pi)) {
        win_reason(r, "not started", GetLastError());
        goto finish;
    }
    started = 1;
    if (!g_assign_job(job, pi.hProcess)) {
        win_reason(r, "not started", GetLastError());
        TerminateProcess(pi.hProcess, 255);
        goto finish;
    }
    ResumeThread(pi.hThread);
    /* the child's ends are ours to close now: the pipes end when the child's tree lets go of them */
    CloseHandle(out_w); out_w = NULL;
    CloseHandle(err_w); err_w = NULL;
    CloseHandle(in_r); in_r = NULL;
    start_tick = GetTickCount();
    out_rd.h = out_r; out_rd.limit = s->limit; out_rd.job = job;
    err_rd.h = err_r; err_rd.limit = s->limit; err_rd.job = job;
    threads[nthreads] = CreateThread(NULL, 0, win_read_main, &out_rd, 0, NULL); if (threads[nthreads]) ++nthreads;
    threads[nthreads] = CreateThread(NULL, 0, win_read_main, &err_rd, 0, NULL); if (threads[nthreads]) ++nthreads;
    if (s->has_input) {
        wr.h = in_w;
        wr.data = s->input;
        wr.len = s->input_len;
        in_w = NULL;
        threads[nthreads] = CreateThread(NULL, 0, win_write_main, &wr, 0, NULL); if (threads[nthreads]) ++nthreads;
    }
    /* the time limit covers the child and the threads that move its output */
    wait_ms = s->timeout_ms ? win_wait_left(start_tick, (DWORD)s->timeout_ms) : INFINITE;
    if (WaitForSingleObject(pi.hProcess, wait_ms) == WAIT_TIMEOUT) {
        g_terminate_job(job, 3);
        status_set = 1;
        r->status = LMX_CMD_TIMED_OUT;
        snprintf(r->reason, sizeof r->reason, "timed out: the child was ended at the time limit");
        WaitForSingleObject(pi.hProcess, INFINITE);
    }
    GetExitCodeProcess(pi.hProcess, &code);
    /* the output of the tree's grandchildren ends with them: the readers are waited for, within the limit */
    if (nthreads) {
        DWORD w2;
        wait_ms = s->timeout_ms ? win_wait_left(start_tick, (DWORD)s->timeout_ms) : INFINITE;
        w2 = WaitForMultipleObjects((DWORD)nthreads, threads, TRUE, wait_ms);
        if (w2 == WAIT_TIMEOUT) {
            g_terminate_job(job, 3);
            if (!status_set) {
                status_set = 1;
                r->status = LMX_CMD_TIMED_OUT;
                snprintf(r->reason, sizeof r->reason, "timed out: the child was ended at the time limit");
            }
            WaitForMultipleObjects((DWORD)nthreads, threads, TRUE, INFINITE);
        }
    }
    if (out_rd.too_much || err_rd.too_much) {
        if (!status_set || r->status != LMX_CMD_TIMED_OUT) {
            status_set = 1;
            r->status = LMX_CMD_TOO_MUCH;
            snprintf(r->reason, sizeof r->reason, "too much output: a stream was over the limit; the child was ended");
        }
    }
    if (!status_set) {
        r->status = LMX_CMD_EXITED;
        r->code = (int)code;
    } else if (r->status == LMX_CMD_NOT_STARTED) {
        r->code = 0;
    }
    r->out = out_rd.blk.data;
    r->out_len = out_rd.blk.len;
    r->err = err_rd.blk.data;
    r->err_len = err_rd.blk.len;
    out_rd.blk.data = NULL;
    err_rd.blk.data = NULL;
    rc = 0;
finish:
    for (i = 0; i < (size_t)nthreads; ++i) if (threads[i]) CloseHandle(threads[i]);
    if (out_r) CloseHandle(out_r);
    if (err_r) CloseHandle(err_r);
    if (in_w) CloseHandle(in_w);
    if (in_r) CloseHandle(in_r);
    if (out_w) CloseHandle(out_w);
    if (err_w) CloseHandle(err_w);
    if (pi.hThread) CloseHandle(pi.hThread);
    if (pi.hProcess) CloseHandle(pi.hProcess);
    if (job) CloseHandle(job);
    if (attrs) delete_attr(attrs);
    free(attrs);
    free(cmdline);
    free(envb);
    free(folder);
    free(app);
    free(cl.p == cmdline ? NULL : cl.p);
    for (i = 0; i < s->envc; ++i) { free(sn ? sn[i] : NULL); free(sv ? sv[i] : NULL); }
    for (i = 0; i < s->unsetc; ++i) free(un ? un[i] : NULL);
    free(sn);
    free(sv);
    free(un);
    free(argv_items);
    free(env_items);
    free(unset_items);
    block_free(&out_rd.blk);
    block_free(&err_rd.blk);
    block_free(&dummy);
    (void)nlines;
    (void)started;
    /* a start the system refused is a result (status 5, return 0); a bad call is -1 */
    if (rc != 0 && strncmp(r->reason, "not started", 11) == 0) rc = 0;
    if (rc != 0 && !r->reason[0]) snprintf(r->reason, sizeof r->reason, "call: failed");
    return rc;
}

#endif /* _WIN32 */

/* The share guard (lmx_share_guard, for the share program): it takes the signals of the shell's traps in tools/k3_share.sh (HUP 129, INT 130,
   TERM 143). A handler only stores the number of the signal. lmx_share_check runs twice in lmx_command_call: right before a child starts and
   right after it has finished and been reaped. If a signal is pending it removes the temporary index and the lock, then ends the program
   with the trap's status. No child is ended here: the shell runs its trap after the foreground command, and so does this. */
static volatile sig_atomic_t lmx_share_sig = 0;
static char *lmx_share_lock = NULL;
static char *lmx_share_tmp = NULL;

static void lmx_share_handler(int sig) {
    lmx_share_sig = (sig_atomic_t)sig;
}

void lmx_share_guard(const char *lock, const char *tmp) {
    free(lmx_share_lock);
    free(lmx_share_tmp);
    lmx_share_lock = lock ? strdup(lock) : NULL;
    lmx_share_tmp = tmp ? strdup(tmp) : NULL;
    signal(SIGINT, lmx_share_handler);
    signal(SIGTERM, lmx_share_handler);
#ifdef SIGHUP
    signal(SIGHUP, lmx_share_handler);
#endif
}

#if defined(_WIN32)
#include <direct.h>
#include <io.h>
#endif

/* the status of the shell's trap for a signal the guard takes */
static int lmx_share_status(int sig) {
#ifdef SIGHUP
    if (sig == SIGHUP) return 129;
#endif
    if (sig == SIGINT) return 130;
    if (sig == SIGTERM) return 143;
    return 128 + sig;
}

static void lmx_share_check(void) {
    int sig = (int)lmx_share_sig;
    if (!sig) return;
    if (lmx_share_tmp) {
#if defined(_WIN32)
        _unlink(lmx_share_tmp);
#else
        unlink(lmx_share_tmp);
#endif
    }
    if (lmx_share_lock) {
#if defined(_WIN32)
        _rmdir(lmx_share_lock);
#else
        rmdir(lmx_share_lock);
#endif
    }
    _exit(lmx_share_status(sig));
}

/* the number of this process: getpid, or GetCurrentProcessId on Windows */
int lmx_process_id(void) {
#if defined(_WIN32)
    return (int)GetCurrentProcessId();
#else
    return (int)getpid();
#endif
}

/* The flat form of lmx_command_run, for the LMX package process.lm2, which packs the texts (once) and passes plain values and addresses.
   out and err come back as malloc'd blocks that the caller frees with free() (as c.free in LMX); reason is written into reason_cap bytes.
   Return 0: the result is filled (status, code, blocks); -1: the call was refused (reason says why). */
int lmx_command_call(size_t argc, const char *argv, size_t argv_len,
                     size_t envc, const char *env, size_t env_len,
                     size_t unsetc, const char *unset, size_t unset_len,
                     const char *folder, const char *input, size_t input_len, int has_input,
                     size_t timeout_ms, size_t limit,
                     int *status, int *code, char **out, size_t *out_len, char **err, size_t *err_len,
                     char *reason, size_t reason_cap) {
    lmx_command_spec s;
    lmx_command_result r;
    int rc;
    memset(&s, 0, sizeof s);
    s.argc = argc;
    s.argv = argv;
    s.argv_len = argv_len;
    s.envc = envc;
    s.env = env;
    s.env_len = env_len;
    s.unsetc = unsetc;
    s.unset = unset;
    s.unset_len = unset_len;
    s.folder = folder;
    s.input = input;
    s.input_len = input_len;
    s.has_input = has_input;
    s.timeout_ms = timeout_ms;
    s.limit = limit;
    lmx_share_check();   /* right before the child starts: a signal that came before ends the program here, and no child is started */
    rc = lmx_command_run(&s, &r);
    lmx_share_check();   /* right after the child has finished and been reaped: a signal that came meanwhile ends the program now */
    if (reason && reason_cap) snprintf(reason, reason_cap, "%s", r.reason);
    if (rc != 0) {
        lmx_command_free(&r);
        return -1;
    }
    *status = r.status;
    *code = r.code;
    *out = r.out;
    *out_len = r.out_len;
    *err = r.err;
    *err_len = r.err_len;
    return 0;
}
