/* lmx-dev/libraries/process/check/process_child.c (helper, 26 December 2026): the child of the checks of process.c. The first argument names
   the mode: args (its arguments back, each in brackets), env NAME (NAME=value, or <unset>), cwd (its working folder), cat (stdin to stdout),
   out N and err N (N bytes to stdout or stderr), exit C, sleep MS, signal (ends itself with SIGTERM; POSIX only), tree MS (prints the pid of a
   grandchild that sleeps MS too, which keeps the output open, and sleeps MS itself). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <io.h>
#include <fcntl.h>
static void sleep_ms(unsigned long ms) { Sleep((DWORD)ms); }
/* the bytes go through unchanged: no CR LF translation in the text mode of the C runtime */
static void binary_stdio(void) {
    _setmode(_fileno(stdin), _O_BINARY);
    _setmode(_fileno(stdout), _O_BINARY);
    _setmode(_fileno(stderr), _O_BINARY);
}
#else
#include <signal.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>
static void sleep_ms(unsigned long ms) {
    struct timespec ts;
    ts.tv_sec = (time_t)(ms / 1000UL);
    ts.tv_nsec = (long)(ms % 1000UL) * 1000000L;
    nanosleep(&ts, NULL);
}
#endif

int main(int argc, char **argv) {
    const char *mode = argc > 1 ? argv[1] : "";
    int i;
#ifdef _WIN32
    binary_stdio();
#endif
    if (!strcmp(mode, "args")) {
        for (i = 2; i < argc; ++i) printf("[%s]\n", argv[i]);
        fflush(stdout);
        return 0;
    }
    if (!strcmp(mode, "env") && argc > 2) {
        const char *v = getenv(argv[2]);
        printf("%s=%s\n", argv[2], v ? v : "<unset>");
        fflush(stdout);
        return 0;
    }
    if (!strcmp(mode, "cwd")) {
        char buf[4096];
#ifdef _WIN32
        WCHAR wbuf[4096];
        DWORD n = GetCurrentDirectoryW(4096, wbuf);
        if (!n || n >= 4096) return 2;
        if (WideCharToMultiByte(CP_UTF8, 0, wbuf, -1, buf, sizeof buf, NULL, NULL) <= 0) return 2;
#else
        if (!getcwd(buf, sizeof buf)) return 2;
#endif
        printf("%s\n", buf);
        fflush(stdout);
        return 0;
    }
    if (!strcmp(mode, "cat")) {
        static char chunk[65536];
        size_t n;
        while ((n = fread(chunk, 1, sizeof chunk, stdin)) > 0) {
            if (fwrite(chunk, 1, n, stdout) != n) return 3;
        }
        fflush(stdout);
        return 0;
    }
    if ((!strcmp(mode, "out") || !strcmp(mode, "err")) && argc > 2) {
        unsigned long n = strtoul(argv[2], NULL, 10);
        FILE *f = mode[0] == 'o' ? stdout : stderr;
        static char chunk[65536];
        memset(chunk, mode[0] == 'o' ? 'o' : 'e', sizeof chunk);
        while (n > 0) {
            size_t take = n > sizeof chunk ? sizeof chunk : (size_t)n;
            if (fwrite(chunk, 1, take, f) != take) return 3;
            n -= take;
        }
        fflush(f);
        return 0;
    }
    if (!strcmp(mode, "nul") && argc > 2) {
        /* binary output: N bytes to stdout, every third one a NUL byte, so the text the caller gets back must keep them */
        unsigned long n = strtoul(argv[2], NULL, 10);
        unsigned long i;
        for (i = 0; i < n; i++) if (putc(i % 3 == 1 ? 0 : 'n', stdout) == EOF) return 3;
        fflush(stdout);
        return 0;
    }
    if (!strcmp(mode, "both") && argc > 3) {
        /* the two streams apart: N bytes of 'o' to stdout, then M bytes of 'e' to stderr */
        unsigned long n = strtoul(argv[2], NULL, 10);
        unsigned long m = strtoul(argv[3], NULL, 10);
        unsigned long i;
        for (i = 0; i < n; i++) if (putc('o', stdout) == EOF) return 3;
        for (i = 0; i < m; i++) if (putc('e', stderr) == EOF) return 3;
        fflush(stdout);
        fflush(stderr);
        return 0;
    }
    if (!strcmp(mode, "exit") && argc > 2) return atoi(argv[2]);
    if (!strcmp(mode, "sleep") && argc > 2) {
        sleep_ms(strtoul(argv[2], NULL, 10));
        return 0;
    }
    if (!strcmp(mode, "signal")) {
#ifdef _WIN32
        return 4;
#else
        raise(SIGTERM);
        return 4;
#endif
    }
    if (!strcmp(mode, "tree") && argc > 2) {
        unsigned long ms = strtoul(argv[2], NULL, 10);
#ifdef _WIN32
        char self[MAX_PATH * 2], line[MAX_PATH * 4];
        STARTUPINFOA si;
        PROCESS_INFORMATION pi;
        memset(&si, 0, sizeof si);
        si.cb = sizeof si;
        if (GetModuleFileNameA(NULL, self, sizeof self) &&
            snprintf(line, sizeof line, "\"%s\" sleep %lu", self, ms) > 0 &&
            CreateProcessA(NULL, line, NULL, NULL, TRUE, 0, NULL, NULL, &si, &pi)) {
            printf("grandchild %lu\n", (unsigned long)pi.dwProcessId);
            fflush(stdout);
            CloseHandle(pi.hThread);
            CloseHandle(pi.hProcess);
        }
#else
        pid_t g = fork();
        if (g == 0) {
            sleep_ms(ms);
            _exit(0);
        }
        printf("grandchild %ld\n", (long)g);
        fflush(stdout);
#endif
        sleep_ms(ms);
        return 0;
    }
    return 2;
}
