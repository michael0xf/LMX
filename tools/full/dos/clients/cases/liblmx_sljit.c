#include "common.h"
#include "sljit/sljit_src/sljitLir.h"

int main(void)
{
    struct sljit_compiler *c = sljit_create_compiler(NULL);
    CHECK(c);
    CHECK(!sljit_emit_enter(c, 0, SLJIT_ARGS0(W), 1, 0, 0));
    CHECK(!sljit_emit_op2(c, SLJIT_ADD, SLJIT_R0, 0, SLJIT_IMM, -2, SLJIT_IMM, 44));
    CHECK(!sljit_emit_return(c, SLJIT_MOV, SLJIT_R0, 0));
    void *code = sljit_generate_code(c, 0, NULL);
    CHECK(code);
    typedef sljit_sw(SLJIT_FUNC * fn)(void);
    printf("%d", (int)((fn)code)());
    sljit_free_code(code, NULL);
    sljit_free_compiler(c);
    return 0;
}
