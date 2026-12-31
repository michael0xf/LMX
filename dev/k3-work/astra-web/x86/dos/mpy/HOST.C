/* A small DJGPP host for one MicroPython script. */
#include "port/micropython_embed.h"
#include "py/compile.h"
#include "py/runtime.h"
#include <stdio.h>
#include <string.h>

void lmx_register(void);
static unsigned long heap[65536];
static char source[65536];

int main(int argc, char **argv)
{
    int stack_top;
    FILE *input = fopen(argc > 1 ? argv[1] : "CHECK.PY", "rb");
    if (!input) return 2;
    size_t n = fread(source, 1, sizeof source, input);
    int bad = ferror(input) || n == sizeof source || memchr(source, 0, n);
    fclose(input);
    if (bad) return 2;
    mp_embed_init(heap, sizeof heap, &stack_top);
    nlr_buf_t nlr;
    if (nlr_push(&nlr) == 0) {
        lmx_register();
        mp_lexer_t *lex = mp_lexer_new_from_str_len(MP_QSTR__lt_stdin_gt_, source, n, 0);
        qstr name = lex->source_name;
        mp_parse_tree_t tree = mp_parse(lex, MP_PARSE_FILE_INPUT);
        mp_call_function_0(mp_compile(&tree, name, true));
        nlr_pop();
    } else {
        mp_obj_print_exception(&mp_plat_print, MP_OBJ_FROM_PTR(nlr.ret_val));
        mp_embed_deinit();
        return 1;
    }
    mp_embed_deinit();
    return 0;
}
