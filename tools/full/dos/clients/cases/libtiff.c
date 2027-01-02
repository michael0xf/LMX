#include "common.h"
extern void TIFFReverseBits(uint8_t *, intptr_t);

int main(void)
{
    unsigned char bits[] = {1, 2};
    TIFFReverseBits(bits, 2);
    hex(bits, 2);
    return 0;
}
