#include "common.h"
#include "spiffs/src/spiffs.h"

int main(void)
{
    spiffs fs = {0};
    unsigned a = SPIFFS_buffer_bytes_for_filedescs(&fs, 1);
    unsigned b = SPIFFS_buffer_bytes_for_filedescs(&fs, 4);
    CHECK(a && b % a == 0);
    printf("%d %u", a > 0, b / a);
    return 0;
}
