#include "common.h"
#include "lmx_cephes.h"

int main(void)
{
    printf("%.1f %.0f", lmx_cephes_ndtr(0), lmx_cephes_gamma(6));
    return 0;
}
