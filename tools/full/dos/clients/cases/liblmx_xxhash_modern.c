#include "common.h"
extern uint32_t LMXC99_XXH_XXH32(const void *, size_t, uint32_t);

int main(void)
{
    printf("%08x", (unsigned)LMXC99_XXH_XXH32("", 0, 0));
    return 0;
}
