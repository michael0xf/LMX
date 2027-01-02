#include "common.h"
#include "monocypher/src/monocypher.h"

int main(void)
{
    unsigned char b[8];
    memset(b, 127, 8);
    crypto_wipe(b, 8);
    hex(b, 8);
    return 0;
}
