#include "common.h"
#include "olive/olive.c"

int main(void)
{
    uint32_t pixels[4] = {0};
    Olivec_Canvas c = olivec_canvas(pixels, 2, 2, 2);
    olivec_fill(c, 0xff336699);
    printf("%08x", (unsigned)pixels[3]);
    return 0;
}
