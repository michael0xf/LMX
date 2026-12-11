#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "stc/csview.h"

int main(void)
{
    const char input[] = "  color=blue  ";
    csview text = csview_trim(csview_from(input));
    isize split = csview_find(text, "=");
    csview value;
    assert(split == 5);
    value = csview_subview(text, split + 1, text.size - split - 1);
    assert(value.size == 4 && csview_equals(value, "blue"));
    assert(strcmp(input, "  color=blue  ") == 0);
    printf("color: %.*s\n", (int)value.size, value.buf);
    return 0;
}
