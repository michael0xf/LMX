#include "common.h"
#include "libtomfloat/tomfloat.h"

int main(void)
{
    mp_float x;
    int cmp;
    CHECK(!mpf_init(&x, 64) && !mpf_const_d(&x, 42) && !mpf_cmp_d(&x, 42, &cmp));
    printf("%d", cmp);
    mpf_clear(&x);
    return 0;
}
