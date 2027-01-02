#include "common.h"
#include "libcorrect/include/fec_shim.h"

int main(void)
{
    void *c = init_rs_char(8, 0x11d, 1, 1, 8, 240);
    CHECK(c);
    uint8_t out[8] = {0};
    encode_rs_char(c, (unsigned char *)"example", out);
    hex(out, 8);
    free_rs_char(c);
    return 0;
}
