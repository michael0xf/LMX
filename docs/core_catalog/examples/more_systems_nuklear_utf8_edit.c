#include <assert.h>
#include <stdio.h>
#include "nuklear.h"
#include <string.h>

int main(void) {
    char memory[32];
    struct nk_str text;
    nk_str_init_fixed(&text, memory, sizeof(memory));
    assert(nk_str_append_text_utf8(&text, "AéB", 3) == 3);
    assert(nk_str_len(&text) == 3 && nk_str_len_char(&text) == 4);
    nk_str_delete_runes(&text, 1, 1);
    assert(nk_str_len(&text) == 2 && nk_str_len_char(&text) == 2);
    assert(memcmp(nk_str_get_const(&text), "AB", 2) == 0);
    nk_str_free(&text);
    puts("Nuklear UTF-8 edit: A\u00e9B -> AB");
    return 0;
}
