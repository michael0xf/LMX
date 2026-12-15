#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "lmx_stroud.h"

int main(void)
{
    double nodes[8],weights[4],integral=0,mass=0;
    assert(lmx_stroud_cn_leg_03_1_size(2)==4);
    lmx_stroud_cn_leg_03_1(2,4,nodes,weights);
    for (int i=0;i<4;++i) {
        double x=nodes[2*i],y=nodes[2*i+1];
        integral+=weights[i]*(x*x+y*y);mass+=weights[i];
    }
    assert(fabs(mass-4)<1e-12);
    assert(fabs(integral-8.0/3.0)<1e-12);
    puts("square area = 4; integral (x^2+y^2) = 8/3");
    return 0;
}
