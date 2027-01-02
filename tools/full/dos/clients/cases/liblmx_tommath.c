#include "common.h"
#include "libtommath/tommath.h"

int main(void)
{
    mp_int x;
    CHECK(!mp_init(&x));
    mp_set_i32(&x, 21);
    CHECK(!mp_add(&x, &x, &x));
    printf("%d", (int)mp_get_i32(&x));
    mp_clear(&x);
    return 0;
}
