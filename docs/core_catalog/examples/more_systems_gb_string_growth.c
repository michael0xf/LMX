#include <assert.h>
#include <stdio.h>
#include "gb.h"
#include <string.h>

int main(void) {
    gbString caption = gb_string_make(gb_heap_allocator(), "Moon");
    assert(caption);
    caption = gb_string_appendc(caption, " base");
    assert(caption && gb_string_length(caption) == 9);
    assert(strcmp(caption, "Moon base") == 0);
    gb_string_free(caption);
    puts("gb string = Moon base; length = 9");
    return 0;
}
