/* printf_judge.c (helper, 27 December 2026; sonnet's request, the judge of both roads of the printf adapter): the exact calls of the list, each through the
   real C library of the pinned TinyCC. For each call: the bytes it writes (into a buffer, or to stdout for fprintf) and its result, one TSV row:
   call<TAB>stdout<TAB>result. The TSV goes to the file named by argv[1] (default judge.tsv); the program's own stdout carries the fprintf bytes only. */
#include <stdio.h>
#include <stddef.h>
#include <string.h>

static FILE *tsv;

static void escape_into(const char *bytes, size_t count, char *out, size_t cap)
{
    size_t at = 0, i;
    for (i = 0; i < count && at + 5 < cap; i++) {
        unsigned char c = (unsigned char) bytes[i];
        if (c == '\n') { out[at++] = '\\'; out[at++] = 'n'; }
        else if (c == '\t') { out[at++] = '\\'; out[at++] = 't'; }
        else if (c == '\\') { out[at++] = '\\'; out[at++] = '\\'; }
        else if (c < 32 || c > 126) { sprintf(out + at, "\\x%02x", c); at += 4; }
        else { out[at++] = (char) c; }
    }
    out[at] = 0;
}

static void row(const char *call, const char *bytes, size_t count, int result)
{
    char esc[512];
    escape_into(bytes, count, esc, sizeof esc);
    fprintf(tsv, "%s\t%s\t%d\n", call, esc, result);
}

int main(int argc, char **argv)
{
    char buf[256];
    char three[3];
    char letters[3];
    int r;
    const char *path = argc > 1 ? argv[1] : "judge.tsv";
    tsv = fopen(path, "w");
    if (tsv == NULL) { return 2; }
    fprintf(tsv, "call\tstdout\tresult\n");

    r = sprintf(buf, "%s %d", "x", 42);
    row("sprintf %s %d x 42", buf, strlen(buf), r);

    r = sprintf(buf, "%ld", 123456789L);
    row("sprintf %ld 123456789", buf, strlen(buf), r);

    r = sprintf(buf, "%lld", 1234567890123LL);
    row("sprintf %lld 1234567890123", buf, strlen(buf), r);

    r = sprintf(buf, "%zu", (size_t) 7);
    row("sprintf %zu 7", buf, strlen(buf), r);

    r = sprintf(buf, "%f", 1.5);
    row("sprintf %f 1.5", buf, strlen(buf), r);

    r = sprintf(buf, "%Lf", (long double) 2.5);
    row("sprintf %Lf 2.5", buf, strlen(buf), r);

    r = sprintf(buf, "%p", (void *) 0x1234);
    row("sprintf %p 0x1234", buf, strlen(buf), r);

    r = sprintf(buf, "%*d", 5, 42);
    row("sprintf %*d 5 42", buf, strlen(buf), r);

    r = sprintf(buf, "%-*.*f", 8, 2, 3.14159);
    row("sprintf %-*.*f 8 2 3.14159", buf, strlen(buf), r);

    r = sprintf(buf, "%%");
    row("sprintf %% (no argument)", buf, strlen(buf), r);

    r = sprintf(buf, "%5s", "ab");
    row("sprintf %5s ab", buf, strlen(buf), r);

    letters[0] = 'a';
    letters[1] = 'b';
    letters[2] = 'c';
    r = sprintf(buf, "%.2s", letters);
    row("sprintf %.2s char[3] abc (no NUL)", buf, strlen(buf), r);

    r = sprintf(buf, "%c", 'Z');
    row("sprintf %c Z", buf, strlen(buf), r);

    r = snprintf(three, 3, "%s", "hello");
    row("snprintf 3 bytes %s hello", three, strlen(three), r);

    r = sprintf(buf, "%d-%s", 7, "z");
    row("sprintf %d-%s 7 z", buf, strlen(buf), r);

    r = fprintf(stdout, "%d|%s\n", 9, "q");
    fflush(stdout);
    row("fprintf stdout %d|%s 9 q", "9|q\n", 4, r);

    fclose(tsv);
    return 0;
}
