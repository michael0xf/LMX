#include "common.h"
#include "sharpyuv/sharpyuv_csp.h"

int main(void)
{
    const SharpYuvConversionMatrix *a = SharpYuvGetConversionMatrix(0),
                                   *b = SharpYuvGetConversionMatrix(3);
    CHECK(a && b);
    printf("%d %d", a->rgb_to_y[0], b->rgb_to_y[0]);
    return 0;
}
