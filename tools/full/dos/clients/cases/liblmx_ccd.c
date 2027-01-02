#include "common.h"
#include "libccd/src/ccd/vec3.h"

int main(void)
{
    ccd_vec3_t p = {{0, 3, 0}}, q = {{0}}, r = {{2, 0, 0}}, t;
    printf("%.0f", ccdVec3PointSegmentDist2(&p, &q, &r, &t));
    return 0;
}
