/* Offline smoke test using both interfaces of a single shared library. */
#include "lmx.h"
#include "lmx_loader.h"
#include <string.h>

static int check_data(void)
{
    static const char input[] = "count: 0\n";
    lmx_ctx *ctx;
    lmx_val *doc, *field = NULL;
    long count;
    int ok;

    if (lmx_abi() != LMX_ABI_1) return 1;
    ctx = lmx_open(LMX_ABI_1);
    if (!ctx) return 1;
    doc = lmx_read(ctx, input, sizeof input - 1);
    if (doc) field = lmx_get(doc, "count");
    ok = field && lmx_as_long(field, &count) == LMX_OK && count == 0;
    lmx_release(field);
    lmx_release(doc);
    return lmx_close(ctx) != LMX_OK || !ok;
}

int main(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "about") == 0)
        return lmx_loader_apply("about", NULL, NULL, NULL, 0, 0);
    if (argc != 1) return 2;
    return check_data() ? 1 : lmx_loader_check();
}
