/* A local client of the same application protocol as the LMX endpoint. */
#include "lmx.h"
#include <stdio.h>
#include <string.h>

int main(void)
{
    static const char request[] =
        "message:\n"
        "    id: \"list-1\"\n"
        "    expression:\n"
        "        invoke:\n"
        "            method: \"tools/list\"\n";
    lmx_ctx *c = lmx_open(LMX_ABI_1);
    lmx_val *reply, *message = NULL, *id = NULL, *body = NULL;
    lmx_val *result = NULL, *json = NULL;
    const void *p;
    size_t n;
    int ok = 0;
    if (!c) return 2;
    reply = lmx_message(c, request, sizeof request - 1);
    if (!reply) goto done;
    message = lmx_get(reply, "message");
    if (!message) goto done;
    id = lmx_get(message, "correlation");
    if (!id || lmx_view(id, &p, &n) || n != 6 || memcmp(p, "list-1", 6)) goto done;
    body = lmx_get(message, "expression");
    if (!body) goto done;
    result = lmx_get(body, "result");
    if (!result) {
        result = lmx_get(body, "failure");
        if (!result) goto done;
    } else ok = 1;
    json = lmx_get(result, "json");
    if (!json || lmx_view(json, &p, &n) || fwrite(p, 1, n, stdout) != n ||
        putchar('\n') == EOF) ok = 0;
done:
    if (!ok && lmx_status(c)) fprintf(stderr, "%s\n", lmx_error(c));
    lmx_release(json);
    lmx_release(result);
    lmx_release(body);
    lmx_release(id);
    lmx_release(message);
    lmx_release(reply);
    if (lmx_close(c) != LMX_OK) return 3;
    return ok ? 0 : 1;
}
