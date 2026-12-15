#include <assert.h>
#include <stdio.h>
#include "vterm.h"
#include <string.h>

int main(void) {
    VTerm *terminal = vterm_new(2, 8);
    assert(terminal);
    VTermScreen *screen = vterm_obtain_screen(terminal);
    vterm_screen_reset(screen, 1);
    assert(vterm_input_write(terminal, "abc\rX", 5) == 5);
    VTermRect area = {0,1,0,3};
    char text[8] = {0};
    assert(vterm_screen_get_text(screen, text, sizeof(text), area) == 3);
    assert(memcmp(text, "Xbc", 3) == 0);
    VTermPos cursor;
    vterm_state_get_cursorpos(vterm_obtain_state(terminal), &cursor);
    assert(cursor.row == 0 && cursor.col == 1);
    vterm_free(terminal);
    puts("terminal text = Xbc; cursor = (0, 1)");
    return 0;
}
