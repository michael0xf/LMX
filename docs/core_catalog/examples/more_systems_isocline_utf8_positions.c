#include <assert.h>
#include <stdio.h>
#include "isocline.h"

int main(void) {
    const char text[] = "Aé猫";
    assert(ic_next_char(text, 0) == 1);
    assert(ic_next_char(text, 1) == 3);
    assert(ic_next_char(text, 3) == 6);
    assert(ic_next_char(text, 6) == -1);
    assert(ic_prev_char(text, 6) == 3);
    assert(ic_prev_char(text, 3) == 1);
    assert(ic_prev_char(text, 1) == 0);
    assert(ic_prev_char(text, 0) == -1);
    puts("UTF-8 boundaries = 0, 1, 3, 6");
    return 0;
}
