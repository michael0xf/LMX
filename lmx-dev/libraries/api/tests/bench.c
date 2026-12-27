/* Linux ABI 1 benchmark. Use an absolute SDK directory and a fresh process.
 * gcc -std=c99 -O2 -I"$SDK" bench.c -L"$SDK" -Wl,-rpath,"$SDK" -llmx -o bench
 * stat -c %s "$SDK/liblmx.so"; sha256sum "$SDK/liblmx.so"
 * readelf -d "$SDK/liblmx.so" | grep NEEDED
 * ./bench 1000; ./bench 10000; ./bench 100000
 * Times exclude input generation and printing. RSS is the process high-water
 * mark through each stage, including the input buffer and the shared library.
 */
#define _POSIX_C_SOURCE 200809L
#include "lmx.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <sys/utsname.h>
#include <time.h>

static double now(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t) != 0) {
        perror("clock_gettime");
        exit(EXIT_FAILURE);
    }
    return (double)t.tv_sec + (double)t.tv_nsec * 1e-9;
}

static void report(const char *stage, double start)
{
    double ms = (now() - start) * 1000;
    struct rusage stats;
    if (getrusage(RUSAGE_SELF, &stats) != 0) {
        perror("getrusage");
        exit(EXIT_FAILURE);
    }
    printf("stage=%s ms=%.6f peak_rss_kib=%ld\n", stage, ms, stats.ru_maxrss);
}

/* The four harvest rows in the guide with a unique id for every row.
 * Compute the expected total independently in hundredths of a ton. */
static char *harvest(size_t rows, size_t *length, double *expected)
{
    static const char header[] =
        "table:\n    columns: (serial \"id\") region crop (real \"tons\") (decimal \"moisture\")\n"
        "    rows:\n";
    static const char *const cells[] = {
        "\"north field\" wheat 12.50 0.14", "\"south field\" corn 8.75 0.19",
        "\"east ridge\" barley 10.00 0.16", "\"river lowland\" rice 21.30 0.22"
    };
    static const long amount[] = {1250, 875, 1000, 2130};
    size_t capacity = sizeof header + rows * 64, used = sizeof header - 1, i;
    long total = 0;
    char *data = malloc(capacity);
    if (!data) return NULL;
    memcpy(data, header, used);
    for (i = 0; i < rows; ++i) {
        int n = snprintf(data + used, capacity - used, "        %zu %s\n", i + 1, cells[i % 4]);
        if (n < 0 || (size_t)n >= capacity - used) {
            free(data);
            return NULL;
        }
        used += (size_t)n;
        total += amount[i % 4];
    }
    *length = used;
    *expected = (double)total / 100.0;
    return data;
}

#define CHECK(test) do { \
    if (!(test)) { \
        fprintf(stderr, "bench.c:%d: %s, LMX status %d: %s\n", __LINE__, \
                #test, lmx_status(ctx), lmx_error(ctx)); \
        goto done; \
    } \
} while (0)

int main(int argc, char **argv)
{
    static const char column[] = "column: \"tons\"\n";
    struct utsname machine;
    size_t rows = 100000, bytes, out_bytes;
    const void *out;
    double start, total, expected;
    char *input;
    int rc = 1;
    lmx_ctx *ctx;
    lmx_val *doc = NULL, *sheet = NULL, *table = NULL;
    lmx_val *options = NULL, *sum = NULL, *output = NULL;

    if (argc == 2) {
        char *end;
        long n = strtol(argv[1], &end, 10);
        if (*end || n < 1 || n > 100000) argc = 0;
        else rows = (size_t)n;
    }
    if (argc != 1 && argc != 2) {
        fputs("usage: bench [rows from 1 to 100000]\n", stderr);
        return 2;
    }
    if (lmx_abi() != LMX_ABI_1 || uname(&machine) != 0) return 2;
    input = harvest(rows, &bytes, &expected);
    if (!input) return 2;
    printf("abi=%lu system=%s kernel=%s cpu=%s rows=%zu columns=5 input_bytes=%zu\n",
           lmx_abi(), machine.sysname, machine.release, machine.machine, rows, bytes);
    start = now();
    ctx = lmx_open(LMX_ABI_1);
    report("lmx_open", start);
    if (!ctx) {
        free(input);
        return 2;
    }
    start = now();
    doc = lmx_read(ctx, input, bytes);
    report("lmx_read", start);
    free(input);
    CHECK(doc);
    sheet = lmx_get(doc, "table");
    CHECK(sheet);
    options = lmx_read(ctx, column, sizeof column - 1);
    CHECK(options);
    start = now();
    table = lmx_do(ctx, "table.open", sheet, NULL);
    report("table.open", start);
    CHECK(table);
    start = now();
    sum = lmx_do(ctx, "table.sum", table, options);
    report("table.sum", start);
    CHECK(sum && lmx_as_double(sum, &total) == LMX_OK);
    CHECK(total >= expected - expected * 1e-10 && total <= expected + expected * 1e-10);
    start = now();
    output = lmx_write(doc);
    CHECK(output && lmx_view(output, &out, &out_bytes) == LMX_OK && out && out_bytes);
    report("lmx_write+lmx_view", start);
    printf("tons=%.2f output_bytes=%zu\n", total, out_bytes);
    rc = 0;
done:
    lmx_release(output);
    lmx_release(sum);
    lmx_release(options);
    lmx_release(table);
    lmx_release(sheet);
    lmx_release(doc);
    if (lmx_close(ctx) != LMX_OK) return 3;
    return rc;
}
