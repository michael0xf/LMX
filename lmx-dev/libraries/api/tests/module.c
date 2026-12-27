/* A hand-written fixture for ABI 1 ownership and method lifetime tests. */
#define LMX_MODULE_BUILD
#include "lmx_module.h"

static int answer(const long *args, long *out)
{
    (void)args;
    *out = 42;
    return 0;
}

const lmx_module *lmx_module_v1(void)
{
    static const lmx_entry entry = { "test.answer", "fixture.answer", NULL, 0, answer };
    static const lmx_module module = { LMX_MODULE_ABI, 1, &entry };
    return &module;
}
