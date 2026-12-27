/* C90 client for the harvest report in html/c-api.{ru,en}.md.
 * From the repository root, use the headers and library of ABI 1:
 * gcc -std=c90 -Ihtml/c-api lmx-dev/libraries/api/tests/table.c -L. -llmx -o table
 */
#include "lmx.h"
#include <stdio.h>
#include <string.h>

static const char harvest[] =
    "table:\n"
    "    columns: (serial \"id\") region           crop    (real \"tons\") (decimal \"moisture\")\n"
    "    rows:\n"
    "             1             \"north field\"    wheat   12.50         0.14\n"
    "             2             \"south field\"    corn    8.75          0.19\n"
    "             3             \"east ridge\"     barley  10.00         0.16\n"
    "             4             \"river lowland\"  rice    21.30         0.22\n";

static lmx_val *query(lmx_ctx *c, lmx_val *table, const char *operation,
                      const char *options)
{
    lmx_val *result, *args = lmx_read(c, options, strlen(options));
    if (!args) return NULL;
    result = lmx_do(c, operation, table, args);
    lmx_release(args);
    return result;
}

static int near_value(double actual, double expected)
{
    return actual >= expected - 1e-10 && actual <= expected + 1e-10;
}

static int south_field(lmx_val *value)
{
    const void *bytes;
    size_t length;
    return value && lmx_view(value, &bytes, &length) == LMX_OK &&
           length == 11 && bytes && memcmp(bytes, "south field", 11) == 0;
}

/* Compare all row indices, then sum the original cells at those indices.
 * This independently checks table.where without requiring table.select. */
static int check_rows(lmx_val *selection, lmx_val *rows, const long *expected,
                      size_t count, double tons)
{
    size_t n, i;
    double total = 0;
    if (!selection || lmx_count(selection, &n) != LMX_OK || n != count)
        return 0;
    for (i = 0; i < n; ++i) {
        long row;
        double value;
        lmx_val *entry = lmx_at(selection, i);
        int ok = entry && lmx_as_long(entry, &row) == LMX_OK && row == expected[i];
        lmx_release(entry);
        if (!ok) return 0;
        entry = lmx_at(rows, (size_t)row * 5 + 3);
        ok = entry && lmx_as_double(entry, &value) == LMX_OK;
        lmx_release(entry);
        if (!ok) return 0;
        total += value;
    }
    return near_value(total, tons);
}

#define CHECK(expr) do { \
    if (!(expr)) { \
        fprintf(stderr, "table.c:%d: %s: %s\n", __LINE__, #expr, lmx_error(c)); \
        goto done; \
    } \
} while (0)

static int check_report(lmx_ctx *c, lmx_val *doc)
{
    static const long found[] = { 1 };
    static const long selected[] = { 0, 2, 3 };
    lmx_val *sheet = NULL, *columns = NULL, *rows = NULL, *table = NULL;
    lmx_val *answer = NULL;
    size_t n;
    double value;
    int ok = 0;

    sheet = lmx_get(doc, "table");
    CHECK(sheet);
    columns = lmx_get(sheet, "columns");
    CHECK(columns && lmx_count(columns, &n) == LMX_OK && n == 5);
    rows = lmx_get(sheet, "rows");
    CHECK(rows && lmx_count(rows, &n) == LMX_OK && n == 20);
    answer = lmx_at(rows, 6);
    CHECK(south_field(answer));
    lmx_release(answer);
    answer = NULL;

    table = lmx_do(c, "table.open", sheet, NULL);
    CHECK(table);
    answer = query(c, table, "table.cell", "row: 1\ncolumn: \"region\"\n");
    CHECK(south_field(answer));
    lmx_release(answer);
    answer = query(c, table, "table.cell", "row: 1\ncolumn: \"tons\"\n");
    CHECK(answer && lmx_as_double(answer, &value) == LMX_OK && near_value(value, 8.75));
    lmx_release(answer);
    answer = query(c, table, "table.sum", "column: \"tons\"\n");
    CHECK(answer && lmx_as_double(answer, &value) == LMX_OK && near_value(value, 52.55));
    lmx_release(answer);
    answer = query(c, table, "table.find", "key: 2\n");
    CHECK(check_rows(answer, rows, found, 1, 8.75));
    lmx_release(answer);
    answer = query(c, table, "table.where",
                   "column: \"tons\"\nop: \"ge\"\nvalue: 10.00\n");
    CHECK(check_rows(answer, rows, selected, 3, 43.80));
    ok = 1;

done:
    lmx_release(answer);
    lmx_release(table);
    lmx_release(rows);
    lmx_release(columns);
    lmx_release(sheet);
    return ok;
}

int main(void)
{
    static const char incomplete[] = "columns: id tons\nrows: 1 2 3\n";
    lmx_ctx *c;
    lmx_val *doc = NULL, *output = NULL, *copy = NULL;
    lmx_val *bad = NULL, *table = NULL;
    const void *data;
    size_t size;
    int rc = 1;

    if (lmx_abi() != LMX_ABI_1) return 2;
    c = lmx_open(LMX_ABI_1);
    if (!c) return 2;
    doc = lmx_read(c, harvest, sizeof harvest - 1);
    CHECK(doc && check_report(c, doc));
    output = lmx_write(doc);
    CHECK(output && lmx_view(output, &data, &size) == LMX_OK);
    copy = lmx_read(c, data, size);
    CHECK(copy && check_report(c, copy));

    bad = lmx_read(c, incomplete, sizeof incomplete - 1);
    CHECK(bad);
    table = lmx_do(c, "table.open", bad, NULL);
    CHECK(!table && lmx_status(c) != LMX_OK);
    rc = 0;

done:
    lmx_release(table);
    lmx_release(bad);
    lmx_release(copy);
    lmx_release(output);
    lmx_release(doc);
    if (lmx_close(c) != LMX_OK) return 3;
    if (!rc) puts("table: sum 52.55, rows 0/2/3 sum 43.80, round trip OK");
    return rc;
}
