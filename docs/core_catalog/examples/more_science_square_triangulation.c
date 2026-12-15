#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "tesselator.h"

int main(void)
{
    TESSreal contour[8]={0,0,2,0,2,2,0,2};
    TESStesselator *tess=tessNewTess(NULL);assert(tess!=NULL);
    tessAddContour(tess,2,contour,2*sizeof(TESSreal),4);
    assert(tessTesselate(tess,TESS_WINDING_ODD,TESS_POLYGONS,3,2,NULL));
    int count=tessGetElementCount(tess);assert(count==2);
    const TESSreal *vertices=tessGetVertices(tess);
    const TESSindex *indices=tessGetElements(tess);
    double area=0;
    for(int i=0;i<count;++i) {
        int a=indices[3*i],b=indices[3*i+1],c=indices[3*i+2];
        assert(a!=TESS_UNDEF && b!=TESS_UNDEF && c!=TESS_UNDEF);
        double ux=vertices[2*b]-vertices[2*a],uy=vertices[2*b+1]-vertices[2*a+1];
        double vx=vertices[2*c]-vertices[2*a],vy=vertices[2*c+1]-vertices[2*a+1];
        area+=0.5*fabs(ux*vy-uy*vx);
    }
    assert(fabs(area-4)<1e-6);
    tessDeleteTess(tess);
    puts("square triangulation = 2 triangles; total area = 4");
    return 0;
}
