#include "common.h"
#include "pffft/include/pffft/pffft.h"

int main(void)
{
    printf("%d %d", pffft_is_valid_size(128, 0), pffft_is_valid_size(127, 0));
    return 0;
}
