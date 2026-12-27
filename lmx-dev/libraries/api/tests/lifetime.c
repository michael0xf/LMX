/* ABI 1 client. SDK points to the unpacked directory.
 * gcc -std=c90 -pedantic-errors -I"$SDK" lifetime.c -L"$SDK" -Wl,-rpath,"$SDK" -llmx -o lifetime
 * On Linux add -fsanitize=leak to check the default 10000 cycles. For
 * glibc tracing build with -DLMX_TEST_MTRACE instead and run with
 * LD_PRELOAD=libc_malloc_debug.so.0 MALLOC_TRACE="$PWD/trace.log" ./lifetime
 * mtrace ./lifetime "$PWD/trace.log"
 * ./lifetime --quick runs the same contract checks with just ten cycles.
 */
#include "lmx.h"
#include <float.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef LMX_TEST_MTRACE
#include <mcheck.h>
#endif

/* UTF-8 for Moscow in Russian, independent of the compiler's code page. */
#define CITY "\320\234\320\276\321\201\320\272\320\262\320\260"
#define CHECK(test) do { \
    if (!(test)) { \
        fprintf(stderr, "lifetime.c:%d: %s\n", __LINE__, #test); \
        exit(EXIT_FAILURE); \
    } \
} while (0)
#define STATUS(call, expected) do { \
    int actual = (call); \
    if (actual != (expected)) { \
        fprintf(stderr, "lifetime.c:%d: %s returned %d, expected %s\n", \
                __LINE__, #call, actual, #expected); \
        exit(EXIT_FAILURE); \
    } \
} while (0)

static void kind_is(lmx_val *v, int expected)
{
    int kind = -1;
    CHECK(v);
    STATUS(lmx_kind(v, &kind), LMX_OK);
    CHECK(kind == expected);
}

static void bytes_are(lmx_val *v, const char *expected, size_t length)
{
    const void *p = NULL;
    size_t n = (size_t)-1;
    CHECK(v);
    STATUS(lmx_view(v, &p, &n), LMX_OK);
    CHECK(n == length && (!n || (p && memcmp(p, expected, n) == 0)));
}

static void integer_is(lmx_val *v, long expected)
{
    long value = ~expected;
    CHECK(v);
    STATUS(lmx_as_long(v, &value), LMX_OK);
    CHECK(value == expected);
}

static void field_is(lmx_val *doc, const char *name, long expected)
{
    lmx_val *field = lmx_get(doc, name);
    integer_is(field, expected);
    lmx_release(field);
}

static void scalars(lmx_ctx *c)
{
    char text[] = CITY "\0!";
    char bytes[] = "\377\0x\0";
    lmx_val *v;
    int i;
    double real = -2.0;

    v = lmx_text(c, text, sizeof text - 1);
    text[0] = 0;
    kind_is(v, LMX_TEXT);
    bytes_are(v, CITY "\0!", sizeof text - 1);
    lmx_release(v);
    v = lmx_bytes(c, bytes, sizeof bytes - 1);
    bytes[0] = 0;
    kind_is(v, LMX_BYTES);
    bytes_are(v, "\377\0x\0", sizeof bytes - 1);
    lmx_release(v);
    v = lmx_bytes(c, NULL, 0);
    kind_is(v, LMX_BYTES);
    bytes_are(v, "", 0);
    lmx_release(v);
    v = lmx_text(c, NULL, 0);
    kind_is(v, LMX_TEXT);
    bytes_are(v, "", 0);
    lmx_release(v);
    v = lmx_new(c, LMX_NULL);
    kind_is(v, LMX_NULL);
    lmx_release(v);
    CHECK(!lmx_text(c, "\300\200", 2));
    STATUS(lmx_status(c), LMX_ARGUMENT);
    CHECK(!lmx_bytes(c, NULL, 1));
    STATUS(lmx_status(c), LMX_ARGUMENT);
    CHECK(!lmx_text(c, NULL, 1));
    STATUS(lmx_status(c), LMX_ARGUMENT);
    CHECK(!lmx_read(c, NULL, 1));
    STATUS(lmx_status(c), LMX_ARGUMENT);
    CHECK(!lmx_bool(c, 2));
    STATUS(lmx_status(c), LMX_ARGUMENT);
    for (i = 0; i <= 1; ++i) {
        v = lmx_bool(c, i);
        kind_is(v, LMX_BOOL);
        integer_is(v, i);
        lmx_release(v);
    }
    v = lmx_double(c, 8.75);
    kind_is(v, LMX_REAL);
    STATUS(lmx_as_double(v, &real), LMX_OK);
    CHECK(real == 8.75);
    lmx_release(v);
}

static void limits(lmx_ctx *c)
{
    char input[sizeof(long) * CHAR_BIT + 16];
    lmx_val *doc, *v;
    long n = 13;
    double result = 2.5;

    sprintf(input, "n: %ld\n", LONG_MAX);
    doc = lmx_read(c, input, strlen(input));
    CHECK(doc);
    field_is(doc, "n", LONG_MAX);
    STATUS(lmx_put_long(doc, "n", LONG_MIN), LMX_OK);
    field_is(doc, "n", LONG_MIN);
    lmx_release(doc);
    v = lmx_long(c, LONG_MAX);
    integer_is(v, LONG_MAX);
    if (FLT_RADIX == 2 && sizeof(long) * CHAR_BIT - 1 > DBL_MANT_DIG) {
        STATUS(lmx_as_double(v, &result), LMX_RANGE);
        CHECK(result == 2.5);
    }
    lmx_release(v);
    sprintf(input, "n: %lu\n", (unsigned long)LONG_MAX + 1UL);
    doc = lmx_read(c, input, strlen(input));
    CHECK(doc);
    v = lmx_get(doc, "n");
    CHECK(v);
    STATUS(lmx_as_long(v, &n), LMX_RANGE);
    CHECK(n == 13);
    lmx_release(v);
    lmx_release(doc);
}

static void data_only(lmx_ctx *c)
{
    static const char source[] =
        "include: \"not-a-module.lm2\"\nempty:\ntext: \"\"\n"
        "pair: 0 1\nquoted: \"42\"\nexpression: x + y\ncall: missing(17)\n";
    static const char *names[] = {"pair", "quoted", "expression", "call"};
    lmx_val *doc = lmx_read(c, source, sizeof source - 1), *v;
    size_t i, n = 25;
    long number = 42;
    CHECK(doc);
    v = lmx_get(doc, "empty");
    kind_is(v, LMX_STRUCT);
    STATUS(lmx_count(v, &n), LMX_OK);
    CHECK(n == 0);
    lmx_release(v);
    v = lmx_get(doc, "text");
    bytes_are(v, "", 0);
    lmx_release(v);
    for (i = 0; i < sizeof names / sizeof names[0]; ++i) {
        v = lmx_get(doc, names[i]);
        CHECK(v);
        STATUS(lmx_as_long(v, &number), LMX_TYPE);
        CHECK(number == 42);
        lmx_release(v);
    }
    lmx_release(doc);
}

static void duplicates(lmx_ctx *c)
{
    static const char input[] = "tag: 1\ntag: 2\n";
    lmx_val *doc = lmx_read(c, input, sizeof input - 1), *v, *value;
    size_t n;
    CHECK(doc);
    CHECK(!lmx_get(doc, "absent"));
    STATUS(lmx_status(c), LMX_NOT_FOUND);
    CHECK(!lmx_get(doc, "tag"));
    STATUS(lmx_status(c), LMX_AMBIGUOUS);
    CHECK(!lmx_nth(doc, "tag", 3, 2));
    STATUS(lmx_status(c), LMX_NOT_FOUND);
    CHECK(!lmx_at(doc, 2));
    STATUS(lmx_status(c), LMX_RANGE);
    CHECK(!lmx_key(doc, (size_t)-1));
    STATUS(lmx_status(c), LMX_RANGE);
    v = lmx_nth(doc, "tag-extra", 3, 1);
    integer_is(v, 2);
    value = lmx_long(c, 9);
    CHECK(value);
    STATUS(lmx_put_long(doc, "tag", 9), LMX_AMBIGUOUS);
    STATUS(lmx_put(doc, "tag", value), LMX_AMBIGUOUS);
    STATUS(lmx_erase(doc, (size_t)-1), LMX_RANGE);
    integer_is(v, 2); /* Failed edits leave the previous revision live. */
    lmx_release(v);
    v = lmx_nth(doc, "tag", 3, 0);
    integer_is(v, 1);
    lmx_release(v);
    STATUS(lmx_count(doc, &n), LMX_OK);
    CHECK(n == 2);
    STATUS(lmx_erase(doc, 0), LMX_OK);
    field_is(doc, "tag", 2);
    STATUS(lmx_append(doc, "a.b\\c", value), LMX_OK);
    lmx_release(value);
    field_is(doc, "a.b\\c", 9);
    lmx_release(doc);
}

static void diagnostic(lmx_ctx *c)
{
    static const char bad[] = "city: \"" CITY "\"\nbroken: )\n";
    lmx_val *snapshot, *field, *temporary = lmx_long(c, 7);
    const void *p;
    size_t n;
    CHECK(temporary);
    CHECK(!lmx_read(c, bad, sizeof bad - 1));
    STATUS(lmx_status(c), LMX_PARSE);
    CHECK(lmx_error(c) && *lmx_error(c));
    snapshot = lmx_diagnostic(c);
    CHECK(snapshot);
    lmx_release(temporary);
    STATUS(lmx_status(c), LMX_PARSE);
    CHECK(lmx_error(c) && *lmx_error(c));
    temporary = lmx_long(c, 8);
    CHECK(temporary);
    STATUS(lmx_status(c), LMX_OK);
    lmx_release(temporary);
    field_is(snapshot, "code", LMX_PARSE);
    field_is(snapshot, "line", 2);
    field_is(snapshot, "column", 9);
    field_is(snapshot, "offset", (long)(strchr(bad, ')') - bad));
    field = lmx_get(snapshot, "message");
    CHECK(field && lmx_view(field, &p, &n) == LMX_OK && p && n);
    lmx_release(field);
    field = lmx_get(snapshot, "operation");
    CHECK(field && lmx_view(field, &p, &n) == LMX_OK && p && n);
    lmx_release(field);
    STATUS(lmx_close(c), LMX_BUSY);
    lmx_release(snapshot);
    STATUS(lmx_status(c), LMX_BUSY);
}

static void revisions(lmx_ctx *c)
{
    static const char input[] = "count: 0\ncity: \"" CITY "\"\n";
    lmx_ctx *other = lmx_open(LMX_ABI_1);
    lmx_val *doc = lmx_read(c, input, sizeof input - 1);
    lmx_val *city, *count, *foreign, *value;
    const void *old, *unchanged = input;
    size_t n, size = 31;
    long number = 37;
    CHECK(other && doc);
    city = lmx_get(doc, "city");
    count = lmx_get(doc, "count");
    kind_is(count, LMX_STRUCT);
    CHECK(city);
    STATUS(lmx_view(city, &old, &n), LMX_OK);
    CHECK(old && n == sizeof CITY - 1 && !memcmp(old, CITY, n));
    foreign = lmx_long(other, 5);
    CHECK(foreign);
    STATUS(lmx_put(doc, "count", foreign), LMX_CONTEXT);
    STATUS(lmx_status(c), LMX_CONTEXT);
    integer_is(count, 0);
    field_is(doc, "count", 0);
    lmx_release(foreign);
    STATUS(lmx_close(other), LMX_OK);

    value = lmx_text(c, "new", 3);
    CHECK(value);
    STATUS(lmx_put(doc, "city", value), LMX_OK);
    lmx_release(value);
    STATUS(lmx_as_long(count, &number), LMX_STALE);
    CHECK(number == 37);
    STATUS(lmx_view(city, &unchanged, &size), LMX_STALE);
    CHECK(unchanged == input && size == 31);
    value = lmx_get(doc, "city");
    bytes_are(value, "new", 3);
    lmx_release(value);
    lmx_release(doc);
    lmx_release(count);
    STATUS(lmx_close(c), LMX_BUSY);
    CHECK(!memcmp(old, CITY, n)); /* Acquired before edit, valid until release. */
    lmx_release(city);
}

static void nested_edit(lmx_ctx *c)
{
    static const char input[] = "box:\n    count: 0\n";
    lmx_val *root = lmx_read(c, input, sizeof input - 1);
    lmx_val *box, *saved;
    const void *p;
    size_t n;
    CHECK(root);
    box = lmx_get(root, "box");
    CHECK(box);
    STATUS(lmx_put_long(box, "count", 1), LMX_OK);
    field_is(box, "count", 1);
    lmx_release(box);
    saved = lmx_write(root);
    CHECK(saved);
    lmx_release(root);
    STATUS(lmx_view(saved, &p, &n), LMX_OK);
    CHECK(p && n);
    root = lmx_read(c, p, n);
    CHECK(root);
    lmx_release(saved);
    box = lmx_get(root, "box");
    CHECK(box);
    field_is(box, "count", 1);
    lmx_release(box);
    lmx_release(root);
}

static void cycle(long iteration)
{
    static const char input[] = "count: 0\n)";
    lmx_ctx *c = lmx_open(LMX_ABI_1);
    lmx_val *doc, *field;
    CHECK(c);
    doc = lmx_read(c, input, 9); /* The trailing ')' is outside the slice. */
    CHECK(doc);
    STATUS(lmx_put_long(doc, "count", iteration), LMX_OK);
    field = lmx_get(doc, "count");
    CHECK(field);
    lmx_release(doc);
    if (iteration == 1) STATUS(lmx_close(c), LMX_BUSY);
    integer_is(field, iteration);
    lmx_release(field);
    STATUS(lmx_close(c), LMX_OK);
}

int main(int argc, char **argv)
{
    lmx_ctx *c;
    long i, runs = 10000;
    if (argc == 2 && !strcmp(argv[1], "--quick")) runs = 10;
    else if (argc != 1) {
        fputs("usage: lifetime [--quick]\n", stderr);
        return 2;
    }
#ifdef LMX_TEST_MTRACE
    mtrace();
#endif
    CHECK(LMX_ABI_1 == 1UL && lmx_abi() == LMX_ABI_1);
    CHECK(!lmx_open(0) && !lmx_open(LMX_ABI_1 + 1UL));
    lmx_release(NULL);
    c = lmx_open(LMX_ABI_1);
    CHECK(c);
    scalars(c);
    limits(c);
    data_only(c);
    duplicates(c);
    diagnostic(c);
    revisions(c);
    nested_edit(c);
    STATUS(lmx_close(c), LMX_OK);
    for (i = 1; i <= runs; ++i) cycle(i);
#ifdef LMX_TEST_MTRACE
    muntrace();
#endif
    printf("PASS ABI 1 lifetime, diagnostics and %ld open/edit/release cycles\n", runs);
    return 0;
}
