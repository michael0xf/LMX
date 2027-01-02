#include "common.h"
/* The collection uses CCD_DOUBLE on every native target. */
typedef struct { double v[3]; } ccd_vec3_t;
extern double ccdVec3PointSegmentDist2(const ccd_vec3_t *, const ccd_vec3_t *,
                                        const ccd_vec3_t *, ccd_vec3_t *);

int main(void)
{
    ccd_vec3_t p = {{0, 3, 0}}, q = {{0}}, r = {{2, 0, 0}}, t;
    printf("%.0f", ccdVec3PointSegmentDist2(&p, &q, &r, &t));
    return 0;
}
