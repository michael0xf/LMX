#include "common.h"
#include "libfixmatrix/fixarray.h"

int main(void)
{
    fix16_t a[] = {3 << 16, 4 << 16};
    printf("%d", (int)fa16_norm(a, 1, 2));
    return 0;
}
