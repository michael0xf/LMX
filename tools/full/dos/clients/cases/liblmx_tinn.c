#include "common.h"
#include "tinn/Tinn.h"

int main(void)
{
    Tinn t = xtbuild(2, 3, 1);
    float x[] = {1, 0};
    float *y = xtpredict(t, x);
    CHECK(y);
    printf("%d %d %d %d", t.nips, t.nhid, t.nops, !!isfinite(y[0]));
    xtfree(t);
    return 0;
}
