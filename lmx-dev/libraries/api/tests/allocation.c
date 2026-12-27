/* GNU ld fault injection for the SDK. Build this client and the SDK
   objects into one executable with --wrap=malloc,calloc,realloc. */
#include "lmx.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern void *__real_malloc(size_t);
extern void *__real_calloc(size_t, size_t);
extern void *__real_realloc(void *, size_t);
static int at, count, failed;

static int refuse(void)
{
    if (at && ++count == at) { failed = 1; return 1; }
    return 0;
}
void *__wrap_malloc(size_t n) { return refuse() ? NULL : __real_malloc(n); }
void *__wrap_calloc(size_t n, size_t size) { return refuse() ? NULL : __real_calloc(n, size); }
void *__wrap_realloc(void *p, size_t n) { return refuse() ? NULL : __real_realloc(p, n); }

static int trial(int which, int step)
{
    lmx_ctx *c = lmx_open(1);
    lmx_val *doc = lmx_read(c, "count: 0\n", 9);
    lmx_val *before = lmx_get(doc, "count");
    lmx_val *after, *input;
    int status;
    long n = -1;
    static char large[8192];
    memset(large, 'a', sizeof large);
    input = lmx_text(c, large, sizeof large);
    if (!doc || !before || !input) return -1;
    count = failed = 0;
    at = step;
    status = which ? lmx_put(doc, "name", input) : lmx_put_long(doc, "count", 1);
    at = 0;
    if (status) {
        if (lmx_as_long(before, &n) || n != 0) return -1;
        after = lmx_get(doc, "count");
        if (!after || lmx_as_long(after, &n) || n != 0) return -1;
        if (lmx_get(doc, "name") || lmx_status(c) != LMX_NOT_FOUND) return -1;
        lmx_release(after);
        if (lmx_put_long(doc, "count", 1)) return -1;
    }
    if (lmx_as_long(before, &n) != LMX_STALE) return -1;
    after = lmx_get(doc, "count");
    if (!after || lmx_as_long(after, &n) || n != (which && !status ? 0 : 1)) return -1;
    if (which && !status) {
        const void *bytes;
        size_t size;
        lmx_val *text = lmx_get(doc, "name");
        if (!text || lmx_view(text, &bytes, &size) || size != sizeof large ||
            memcmp(large, bytes, size)) return -1;
        lmx_release(text);
    }
    lmx_release(after);
    lmx_release(input);
    lmx_release(before);
    lmx_release(doc);
    if (lmx_close(c)) return -1;
    return failed;
}
int main(void)
{
    for (int which = 0; which < 2; ++which) {
        for (int step = 1; ; ++step) {
            int status = trial(which, step);
            if (status < 0) {
                fprintf(stderr, "Inconsistent edit %d, allocation %d\n", which, step);
                return 1;
            }
            if (!status) {
                printf("edit %d: %d allocation sites tested\n", which, step - 1);
                break;
            }
        }
    }
    return 0;
}
