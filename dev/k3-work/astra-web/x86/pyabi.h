/* LMX data operations shared by the two 32-bit Python hosts.
 * Keep the borrowed view alive until the interpreter copies it. */
#ifndef LMX_PYABI_H
#define LMX_PYABI_H
#ifdef __DJGPP__
#include "LMX.H"
#else
#include "lmx.h"
#endif

typedef struct {
    lmx_ctx *ctx;
    lmx_val *doc, *value;
    const void *data;
    size_t size;
    long number;
} lmx_py_result;

static void lmx_py_clear(lmx_py_result *r)
{
    lmx_release(r->value);
    lmx_release(r->doc);
    if (r->ctx) lmx_close(r->ctx);
}

/* Pass an initialized, empty result. The caller clears it on every exit. */
static int lmx_py_run(lmx_py_result *r, const char *input, size_t size,
                      const char *key, const long *replacement)
{
    if (lmx_abi() != LMX_ABI_1 || !(r->ctx = lmx_open(LMX_ABI_1))) return 0;
    r->doc = lmx_read(r->ctx, input, size);
    if (!r->doc) return 0;
    if (!replacement) {
        r->value = lmx_get(r->doc, key);
        return r->value && lmx_as_long(r->value, &r->number) == LMX_OK;
    }
    if (lmx_put_long(r->doc, key, *replacement) != LMX_OK) return 0;
    r->value = lmx_write(r->doc);
    return r->value && lmx_view(r->value, &r->data, &r->size) == LMX_OK;
}
#endif
