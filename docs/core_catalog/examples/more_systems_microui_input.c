#include <assert.h>
#include <stdio.h>
#include "microui.h"
#include <string.h>

int main(void) {
    mu_Context context;
    mu_init(&context);
    mu_input_text(&context, "hel");
    mu_input_text(&context, "lo");
    mu_input_keydown(&context, MU_KEY_SHIFT);
    mu_input_keydown(&context, MU_KEY_CTRL);
    mu_input_keyup(&context, MU_KEY_SHIFT);
    assert(strcmp(context.input_text, "hello") == 0);
    assert(context.key_down == MU_KEY_CTRL);
    assert(context.key_pressed == (MU_KEY_SHIFT | MU_KEY_CTRL));
    puts("MicroUI: hello; Ctrl held; Shift released");
    return 0;
}
