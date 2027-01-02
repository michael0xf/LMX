#include "common.h"
extern bool utf8_valid_n(const char *, intptr_t);
extern uint32_t utf8_tolower(uint32_t);

int main(void)
{
    printf("%d %04x", utf8_valid_n("Б", 2), (unsigned)utf8_tolower(0x411));
    return 0;
}
