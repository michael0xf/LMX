#include <assert.h>
#include <stdio.h>
#include "fix16.h"

int main(void)
{
    fix16_t x=fix16_from_int(3),y=fix16_from_int(4);
    fix16_t squared=fix16_add(fix16_mul(x,x),fix16_mul(y,y));
    fix16_t length=fix16_sqrt(squared);
    assert(fix16_to_float(length)==5.0f);
    puts("Q16.16 vector length = 5");
    return 0;
}
