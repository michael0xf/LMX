#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "ccd/vec3.h"

int main(void)
{
    ccd_vec3_t a,b,point,nearest;
    ccdVec3Set(&a,0,0,0);ccdVec3Set(&b,4,0,0);ccdVec3Set(&point,2,3,0);
    double squared=ccdVec3PointSegmentDist2(&point,&a,&b,&nearest);
    assert(fabs(squared-9)<1e-12);
    assert(fabs(ccdVec3X(&nearest)-2)<1e-12);
    assert(ccdVec3Y(&nearest)==0 && ccdVec3Z(&nearest)==0);
    puts("nearest point = (2, 0, 0); squared clearance = 9");
    return 0;
}
