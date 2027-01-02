#include "sljitLir.h"
#include <string.h>
int emit(int op,unsigned *data) {
    if (op<0 || op>2) return -1;
    int ops[]={SLJIT_ADD,SLJIT_SUB,SLJIT_MUL};
    struct sljit_compiler *c=sljit_create_compiler(NULL);
    if(!c)return -1;
    sljit_set_context(c,0,SLJIT_ARGS2(W,W_R,W_R),2,0,0);
    sljit_emit_op2(c,ops[op],SLJIT_R0,0,SLJIT_R0,0,SLJIT_R1,0);
    void *code=sljit_generate_code(c,0,NULL);
    if(!code){sljit_free_compiler(c);return -1;}
    size_t len=sljit_get_generated_code_size(c);
    if(len>=4)memcpy(data,code,4);
    sljit_free_code(code,NULL);
    sljit_free_compiler(c);
    return len;
}
