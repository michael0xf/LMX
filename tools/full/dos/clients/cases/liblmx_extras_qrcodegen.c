#include "common.h"
#include "qrcodegen/c/qrcodegen.h"

int main(void)
{
    uint8_t x[4096], y[4096];
    CHECK(qrcodegen_encodeText("LMX", x, y, 0, 1, 40, -1, 1));
    printf("%d", qrcodegen_getSize(y));
    return 0;
}
