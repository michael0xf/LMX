/* Run with a positive number of actors, for example ./actors 3.
 * The host lends each actor this same thread, one turn at a time. */
#include "lmx.h"
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int turn(lmx_ctx *actor, int read_back)
{
    static const char *fields[] = { "message", "expression", "result", "json" };
    static const char expected[] = "{\"result\":7}";
    char request[256];
    const void *data;
    size_t i, size;
    lmx_val *value;

    sprintf(request,
        "message:\n"
        "    id: \"%s\"\n"
        "    expression:\n"
        "        invoke:\n"
        "            method: \"tools/call\"\n"
        "            params:\n"
        "                name: \"post\"\n"
        "                arguments:\n"
        "                    value: %d\n", read_back ? "read" : "add", read_back ? 0 : 7);
    value = lmx_message(actor, request, strlen(request));
    for (i = 0; value && i < sizeof fields / sizeof fields[0]; ++i) {
        lmx_val *next = lmx_get(value, fields[i]);
        lmx_release(value);
        value = next;
    }
    if (!value || lmx_view(value, &data, &size) != LMX_OK ||
        size != sizeof expected - 1 || memcmp(data, expected, size)) {
        lmx_release(value);
        return 0;
    }
    lmx_release(value);
    return 1;
}

int main(int argc, char **argv)
{
    lmx_ctx **actors;
    unsigned long count, i, opened = 0;
    char *end;
    int ok = 0;

    if (argc != 2 || strspn(argv[1], "0123456789") != strlen(argv[1])) return 2;
    errno = 0;
    count = strtoul(argv[1], &end, 10);
    if (errno || *end || !count || count > (size_t)-1 / sizeof *actors) return 2;
    actors = calloc(count, sizeof *actors);
    if (!actors) return 1;
    while (opened < count) {
        actors[opened] = lmx_open(LMX_ABI_1);
        if (!actors[opened]) goto done;
        ++opened;
    }
    for (i = 0; i < count; ++i)
        if (!turn(actors[i], 0)) goto done;
    for (i = count; i > 0; --i) {
        if (!turn(actors[i - 1], 1)) goto done;
        printf("actor %lu: 7\n", i - 1);
    }
    ok = 1;
done:
    while (opened)
        if (lmx_close(actors[--opened]) != LMX_OK) ok = 0;
    free(actors);
    return ok ? 0 : 1;
}
