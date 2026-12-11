#include <assert.h>
#include <stdio.h>
#include <graphemebreak.h>

int main(void)
{
    const utf8_t text[] = {'a', 0xcc, 0x81, 'b'};
    char marks[4];
    init_graphemebreak();
    set_graphemebreaks_utf8(text, 4, NULL, marks);
    assert(marks[0] == GRAPHEMEBREAK_NOBREAK && marks[1] == GRAPHEMEBREAK_INSIDEACHAR);
    assert(marks[2] == GRAPHEMEBREAK_BREAK && marks[3] == GRAPHEMEBREAK_BREAK);
    puts("4 UTF-8 bytes: 2 grapheme clusters");
    return 0;
}
