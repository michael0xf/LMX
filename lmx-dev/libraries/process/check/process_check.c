/* lmx-dev/libraries/process/check/process_check.c (helper, 26 December 2026): the checks of the C core process.c through its own API, with
   process_child as the program. argv[1]: the process_child program; argv[2]: a folder whose name has Cyrillic letters and a space (made by
   check.sh). Each check prints PASS or FAIL; the exit is 0 when every check passed. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#ifndef _WIN32
#include <sys/stat.h>   /* mkdir */
#include <sys/types.h>
#include <signal.h>
#include <time.h>
#include <unistd.h>
#endif
#include "../process.c"

static const char *child;
static char scratch_path[4200];
static const char *scratch = scratch_path;
static int failures;
static int checks;

/* the scratch folder: the given base, and below it a folder whose name has Cyrillic letters and a space (UTF-8 bytes in this source) */
static void make_scratch(const char *base) {
#ifdef _WIN32
    const char *sep = "\\";
#else
    const char *sep = "/";
#endif
    snprintf(scratch_path, sizeof scratch_path, "%s%s%s", base, sep, "каталог с пробелом");
#ifdef _WIN32
    {
        WCHAR *w = to_wide(scratch_path);
        if (w) {
            CreateDirectoryW(w, NULL);
            free(w);
        }
    }
#else
    mkdir(scratch_path, 0755);
#endif
}

#define CHECK(cond, name) do { ++checks; if (cond) printf("PASS %s\n", name); else { printf("FAIL %s\n", name); ++failures; } } while (0)

static size_t pack_list(const char **items, size_t n, char *buf, size_t cap) {
    size_t at = 0, i;
    for (i = 0; i < n; ++i) {
        size_t l = strlen(items[i]) + 1;
        if (at + l > cap) return (size_t)-1;
        memcpy(buf + at, items[i], l);
        at += l;
    }
    return at;
}

static int run_spec(const char **argv, size_t argc, const char **env, size_t envc, const char **unset, size_t unsetc,
                    const char *folder, const char *input, size_t input_len, int has_input, size_t timeout_ms, size_t limit,
                    lmx_command_result *r) {
    static char abuf[16384], ebuf[16384], ubuf[4096];
    lmx_command_spec s;
    size_t al = pack_list(argv, argc, abuf, sizeof abuf);
    size_t el = pack_list(env, 2 * envc, ebuf, sizeof ebuf);
    size_t ul = pack_list(unset, unsetc, ubuf, sizeof ubuf);
    if (al == (size_t)-1 || el == (size_t)-1 || ul == (size_t)-1) return -2;
    memset(&s, 0, sizeof s);
    s.argc = argc;
    s.argv = abuf;
    s.argv_len = al;
    s.envc = envc;
    s.env = ebuf;
    s.env_len = el;
    s.unsetc = unsetc;
    s.unset = ubuf;
    s.unset_len = ul;
    s.folder = folder;
    s.input = input;
    s.input_len = input_len;
    s.has_input = has_input;
    s.timeout_ms = timeout_ms;
    s.limit = limit;
    return lmx_command_run(&s, r);
}

static int out_is(const lmx_command_result *r, const char *want) {
    size_t n = strlen(want);
    return r->out_len == n && (n == 0 || memcmp(r->out, want, n) == 0);
}

static int err_is(const lmx_command_result *r, const char *want) {
    size_t n = strlen(want);
    return r->err_len == n && (n == 0 || memcmp(r->err, want, n) == 0);
}

#ifdef _WIN32
static double mono_ms(void) { return (double)GetTickCount(); }
#endif
static double now_ms(void) { return mono_ms(); }

static void t_args(void) {
    lmx_command_result r;
    const char *argv[6];
    int rc;
    argv[0] = child; argv[1] = "args"; argv[2] = "a b"; argv[3] = ""; argv[4] = "x\"y"; argv[5] = "$HOME";
    rc = run_spec(argv, 6, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && r.code == 0 && out_is(&r, "[a b]\n[]\n[x\"y]\n[$HOME]\n"),
          "args: the words come back exact, no shell (a space, an empty word, a quote, a dollar)");
    lmx_command_free(&r);
}

static void t_env(void) {
    lmx_command_result r;
    const char *argv[3], *env[4], *unset[1];
    int rc;
    argv[0] = child; argv[1] = "env"; argv[2] = "LMX_PROCESS_CHECK_A";
    env[0] = "LMX_PROCESS_CHECK_A"; env[1] = "bar";
    env[2] = "LMX_PROCESS_CHECK_EMPTY"; env[3] = "";
    unset[0] = "HOME";
    rc = run_spec(argv, 3, env, 2, unset, 1, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && out_is(&r, "LMX_PROCESS_CHECK_A=bar\n"),
          "env: a name set is seen by the child");
    lmx_command_free(&r);
    argv[2] = "LMX_PROCESS_CHECK_EMPTY";
    rc = run_spec(argv, 3, env, 2, unset, 1, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && out_is(&r, "LMX_PROCESS_CHECK_EMPTY=\n"), "env: a name set to an empty text is set empty");
    lmx_command_free(&r);
    argv[2] = "HOME";
    rc = run_spec(argv, 3, env, 2, unset, 1, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && out_is(&r, "HOME=<unset>\n"), "env: a name in unset is taken away");
    lmx_command_free(&r);
}

static void t_cwd(void) {
    lmx_command_result r;
    const char *argv[2];
    char want[4400];
    int rc;
    argv[0] = child; argv[1] = "cwd";
#ifndef _WIN32
    {
        /* on macOS /tmp is a link to /private/tmp, and the child's getcwd answers the real path */
        char *real = realpath(scratch, NULL);
        snprintf(want, sizeof want, "%s\n", real ? real : scratch);
        free(real);
    }
#else
    snprintf(want, sizeof want, "%s\n", scratch);
#endif
    rc = run_spec(argv, 2, NULL, 0, NULL, 0, scratch, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && out_is(&r, want),
          "folder: the child starts in a folder whose name has Cyrillic letters and a space");
    lmx_command_free(&r);
}

static void t_input(void) {
    lmx_command_result r;
    const char *argv[2];
    const char *in = "hello\nworld\n";
    int rc;
    argv[0] = child; argv[1] = "cat";
    rc = run_spec(argv, 2, NULL, 0, NULL, 0, NULL, in, strlen(in), 1, 10000, 0, &r);
    if (!(rc == 0 && r.status == LMX_CMD_EXITED && out_is(&r, in)))
        printf("  detail: rc=%d status=%d code=%d out_len=%lu err_len=%lu reason=%s\n", rc, r.status, r.code,
               (unsigned long)r.out_len, (unsigned long)r.err_len, r.reason);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && out_is(&r, in), "input: the text given is the child's standard input, then closed");
    lmx_command_free(&r);
    rc = run_spec(argv, 2, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && r.out_len == 0, "input: none, the standard input is the null device (EOF at once)");
    lmx_command_free(&r);
}

static void t_codes(void) {
    lmx_command_result r;
    const char *argv[3];
    int rc;
    argv[0] = child; argv[1] = "exit"; argv[2] = "3";
    rc = run_spec(argv, 3, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && r.code == 3, "exit: the exit code comes back (3)");
    lmx_command_free(&r);
#if !defined(_WIN32)
    argv[1] = "signal"; argv[2] = NULL;
    rc = run_spec(argv, 2, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_SIGNALLED && r.code == 15, "signal: the child ended by SIGTERM is told by its number (15)");
    lmx_command_free(&r);
#endif
}

static void t_stderr(void) {
    lmx_command_result r;
    const char *argv[3];
    int rc;
    argv[0] = child; argv[1] = "err"; argv[2] = "5";
    rc = run_spec(argv, 3, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_EXITED && err_is(&r, "eeeee") && r.out_len == 0,
          "stderr: its own block; standard output stays empty");
    lmx_command_free(&r);
}

static void t_not_started(void) {
    lmx_command_result r;
    const char *argv[1];
    int rc;
    argv[0] = "/nonexistent-folder-for-process-check/program";
    rc = run_spec(argv, 1, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_NOT_STARTED && strncmp(r.reason, "not started: ", 13) == 0 && strlen(r.reason) > 13,
          "not started: a missing program with its path is told by the system's words");
    lmx_command_free(&r);
    argv[0] = "no_such_program_for_process_check_xyz";
    rc = run_spec(argv, 1, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 10000, 0, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_NOT_STARTED, "not started: a bare name not on the PATH");
    lmx_command_free(&r);
}

static void t_timeout(void) {
    lmx_command_result r;
    const char *argv[3];
    double t0 = now_ms(), took;
    int rc;
    argv[0] = child; argv[1] = "sleep"; argv[2] = "10000";
    rc = run_spec(argv, 3, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 300, 0, &r);
    took = now_ms() - t0;
    CHECK(rc == 0 && r.status == LMX_CMD_TIMED_OUT && took < 5000.0, "timeout: a child that sleeps is ended at its time limit");
    lmx_command_free(&r);
}

#if defined(_WIN32)
static int gone(long pid) {
    HANDLE h = OpenProcess(SYNCHRONIZE, FALSE, (DWORD)pid);
    DWORD w;
    if (!h) return 1;
    w = WaitForSingleObject(h, 3000);
    CloseHandle(h);
    return w == WAIT_OBJECT_0;
}
#else
static int gone(long pid) {
    int i;
    for (i = 0; i < 30; ++i) {
        if (kill((pid_t)pid, 0) != 0 && errno == ESRCH) return 1;
#ifdef __linux__
        {
            char path[64], buf[512];
            FILE *f;
            snprintf(path, sizeof path, "/proc/%ld/stat", pid);
            f = fopen(path, "r");
            if (!f) return 1;
            if (fgets(buf, sizeof buf, f)) {
                char *p = strrchr(buf, ')');
                fclose(f);
                if (p && p[2] == 'Z') return 1;
            } else {
                fclose(f);
            }
        }
#endif
        {
            struct timespec ts = {0, 100000000L};
            nanosleep(&ts, NULL);
        }
    }
    return 0;
}

#endif

static void t_tree(void) {
    lmx_command_result r;
    const char *argv[3];
    long pid = 0;
    int rc;
    argv[0] = child; argv[1] = "tree"; argv[2] = "30000";
    rc = run_spec(argv, 3, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 800, 0, &r);
    if (rc == 0 && r.out_len > 0) {
        char *q = strstr(r.out, "grandchild ");
        if (q) pid = strtol(q + 11, NULL, 10);
    }
    CHECK(rc == 0 && r.status == LMX_CMD_TIMED_OUT && pid > 0, "tree: the time limit ends the child and its output is read");
    CHECK(pid > 0 && gone(pid), "tree: the grandchild that kept the output open is ended too (the whole group or the job)");
    lmx_command_free(&r);
}

static void t_big(void) {
    lmx_command_result r;
    const char *argv[2];
    size_t n = 5u * 1024u * 1024u, i;
    char *in = malloc(n);
    int rc, same = 0;
    if (!in) { CHECK(0, "5 MB: no memory for the test"); return; }
    for (i = 0; i < n; ++i) in[i] = (char)('a' + (i % 23));
    in[n - 1] = '\n';
    argv[0] = child; argv[1] = "cat";
    rc = run_spec(argv, 2, NULL, 0, NULL, 0, NULL, in, n, 1, 60000, 0, &r);
    same = rc == 0 && r.status == LMX_CMD_EXITED && r.out_len == n && memcmp(r.out, in, n) == 0;
    CHECK(same, "5 MB in and 5 MB out at once: the same bytes come back, none lost");
    lmx_command_free(&r);
    free(in);
}

static void t_limit(void) {
    lmx_command_result r;
    const char *argv[3];
    int rc;
    argv[0] = child; argv[1] = "out"; argv[2] = "1000000";
    rc = run_spec(argv, 3, NULL, 0, NULL, 0, NULL, NULL, 0, 0, 30000, 4096, &r);
    CHECK(rc == 0 && r.status == LMX_CMD_TOO_MUCH && r.out_len <= 4096,
          "limit: more output than the limit ends the child with the status too much output, not a silent cut");
    lmx_command_free(&r);
}

static void t_bad_call(void) {
    lmx_command_result r;
    lmx_command_spec s;
    char packed[1024];
    int rc;
    memset(&s, 0, sizeof s);
    memcpy(packed, child, strlen(child) + 1);
    s.argc = 3;
    s.argv = packed;
    s.argv_len = strlen(child) + 1;
    rc = lmx_command_run(&s, &r);
    CHECK(rc == -1, "call: packed texts that do not hold their count are a failed call (-1), not a start");
    lmx_command_free(&r);
    {
        const char *argv[2], *env[2];
        argv[0] = child; argv[1] = "env";
        env[0] = "BAD=NAME"; env[1] = "x";
        rc = run_spec(argv, 2, env, 1, NULL, 0, NULL, NULL, 0, 0, 1000, 0, &r);
        CHECK(rc == -1, "call: a name with = in the environment is a failed call (-1)");
        lmx_command_free(&r);
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: process_check PROCESS_CHILD SCRATCH_FOLDER\n");
        return 2;
    }
    child = argv[1];
    make_scratch(argv[2]);
    t_args();
    t_env();
    t_cwd();
    t_input();
    t_codes();
    t_stderr();
    t_not_started();
    t_timeout();
    t_tree();
    t_big();
    t_limit();
    t_bad_call();
    printf("=== process checks: %d run, %d failed\n", checks, failures);
    return failures ? 1 : 0;
}
