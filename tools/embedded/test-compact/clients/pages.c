#include "lmx.h"
#include <stdio.h>
#include <string.h>

int main(void)
{
    static const char input[] = "pages: 41\n";
    static const char expected[] = "pages: 42";
    static const char request[] =
        "message:\n"
        "    id: \"compact\"\n"
        "    limit: 7200000\n"
        "    expression:\n"
        "        invoke:\n"
        "            method: \"tools/list\"\n";
    lmx_ctx *c = lmx_open(LMX_ABI_1);
    lmx_val *doc = NULL, *field = NULL, *text = NULL, *reply = NULL;
    const void *data;
    size_t size;
    long pages;
    int rc = 1;
    if (!c) return 2;
    doc = lmx_read(c, input, sizeof input - 1);
    if (!doc) goto done;
    field = lmx_get(doc, "pages");
    if (!field || lmx_as_long(field, &pages) != LMX_OK || pages != 41) goto done;
    if (lmx_put_long(doc, "pages", pages + 1) != LMX_OK) goto done;
    text = lmx_write(doc);
    if (!text || lmx_view(text, &data, &size) != LMX_OK) goto done;
    if (size && ((const char *)data)[size - 1] == '\n') --size;
    if (size != sizeof expected - 1 || memcmp(data, expected, size)) goto done;
    reply = lmx_message(c, request, sizeof request - 1);
    if (reply || lmx_status(c) != LMX_UNAVAILABLE) goto done;
    rc = 0;
done:
    if (rc) fprintf(stderr, "Compact test failed, status %d\n", lmx_status(c));
    lmx_release(reply);
    lmx_release(text);
    lmx_release(field);
    lmx_release(doc);
    if (lmx_close(c) != LMX_OK) return 3;
    if (!rc) puts(expected);
    return rc;
}
