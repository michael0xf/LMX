#include <assert.h>
#include <stdio.h>
#include "more_systems_jit_call.h"

int main(void) {
    struct sljit_compiler *compiler = sljit_create_compiler(NULL);
    assert(compiler);
    assert(sljit_emit_enter(compiler, 0, MORE_SYSTEMS_SUM_SIGNATURE, 1, 2, 0) == SLJIT_SUCCESS);
    assert(sljit_emit_op2(compiler, SLJIT_ADD, SLJIT_R0, 0, SLJIT_S0, 0, SLJIT_S1, 0) == SLJIT_SUCCESS);
    assert(sljit_emit_return(compiler, SLJIT_MOV, SLJIT_R0, 0) == SLJIT_SUCCESS);
    void *machineCode = sljit_generate_code(compiler, 0, NULL);
    assert(machineCode);
    sljit_free_compiler(compiler);
    assert(more_systems_call_sum(machineCode, 20, 22) == 42);
    assert(more_systems_call_sum(machineCode, -3, 4) == 1);
    sljit_free_code(machineCode, NULL);
    puts("JIT sums: 20 + 22 = 42; -3 + 4 = 1");
    return 0;
}
