#ifndef MORE_SYSTEMS_JIT_CALL_H
#define MORE_SYSTEMS_JIT_CALL_H
#include <assert.h>
#include <string.h>
#include "sljitLir.h"
#define MORE_SYSTEMS_SUM_SIGNATURE SLJIT_ARGS2(W, W, W)
typedef sljit_sw (SLJIT_FUNC *more_systems_sum_fn)(sljit_sw, sljit_sw);
/* Transfer the native code address without a C object/function-pointer cast. */
static sljit_sw more_systems_call_sum(void *code, sljit_sw a, sljit_sw b) {
    more_systems_sum_fn function;
    assert(sizeof(function) == sizeof(code));
    memcpy(&function, &code, sizeof(function));
    return function(a, b);
}
#endif
