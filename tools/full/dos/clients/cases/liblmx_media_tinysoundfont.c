#include "common.h"
#include "tinysoundfont/tml.h"

int main(void)
{
    const char bytes[] =
        "MThd\0\0\0\x06\0\0\0\x01\0\x60MTrk\0\0\0\x0b\0\xff\x51\x03\x07\xa1\x20\0\xff\x2f\0";
    tml_message *m = tml_load_memory(bytes, sizeof bytes - 1);
    CHECK(m);
    printf("%d", tml_get_tempo_value(m));
    tml_free(m);
    return 0;
}
