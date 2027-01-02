#include "common.h"
#include "extensions/bundles_extra/include/lmx_ea_libc.h"

int main(void)
{
    printf("%d", (int)lmx_ea_strlen("LMX"));
    return 0;
}
