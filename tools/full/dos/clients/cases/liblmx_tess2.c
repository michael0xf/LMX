#include "common.h"
#include "libtess2/Include/tesselator.h"

int main(void)
{
    TESStesselator *t = tessNewTess(0);
    CHECK(t);
    float v[] = {0, 0, 1, 0, 0, 1};
    tessAddContour(t, 2, v, 8, 3);
    CHECK(tessTesselate(t, 0, 0, 3, 2, 0));
    printf("%d", tessGetElementCount(t));
    tessDeleteTess(t);
    return 0;
}
