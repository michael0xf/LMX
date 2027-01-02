#include "common.h"
#include "libfixmath/libfixmath/fix16.h"

int main(void)
{
    printf("%d", (int)fix16_mul(3 << 16, 4 << 16));
    return 0;
}
