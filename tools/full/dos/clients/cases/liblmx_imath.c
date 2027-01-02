#include "common.h"
#include "imath/imath.h"

int main(void)
{
    mpz_t n;
    mp_small x;
    CHECK(!mp_int_init_value(&n, 40) && !mp_int_add_value(&n, 2, &n) && !mp_int_to_int(&n, &x));
    printf("%d", (int)x);
    mp_int_clear(&n);
    return 0;
}
