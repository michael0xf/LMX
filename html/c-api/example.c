/* C90 host for the ABI 1 contract. Expected count after a round trip: 1. */
#include "lmx.h"
#include <limits.h>
#include <stdio.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

int main(void)
{
    static const char input[] = "count: 0\n";
    lmx_ctx *c;
    lmx_val *doc = NULL, *field = NULL, *text = NULL;
    const void *p;
    size_t n;
    long count;
    int rc = 1;

#ifdef _WIN32
    /* Write exactly the UTF-8 bytes returned by LMX, including LF. */
    if (_setmode(_fileno(stdout), _O_BINARY) == -1) return 2;
#endif
    if (lmx_abi() != LMX_ABI_1) return 2;
    c = lmx_open(LMX_ABI_1);
    if (c == NULL) return 2;
    doc = lmx_read(c, input, sizeof input - 1);
    if (!doc) goto error;
    field = lmx_get(doc, "count");
    if (!field || lmx_as_long(field, &count) != LMX_OK) goto error;
    if (count == LONG_MAX) {
        fputs("count overflow\n", stderr);
        goto done;
    }
    if (lmx_put_long(doc, "count", count + 1) != LMX_OK) goto error;
    text = lmx_write(doc);
    if (!text || lmx_view(text, &p, &n) != LMX_OK) goto error;
    if (n && fwrite(p, 1, n, stdout) != n) goto done;
    rc = 0;
    goto done;
error:
    fprintf(stderr, "%s\n", lmx_error(c));
done:
    lmx_release(text);
    lmx_release(field);
    lmx_release(doc);
    if (lmx_close(c) != LMX_OK) return 3;
    return rc;
}
