#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "tinyspline.h"

int main(void)
{
    tsBSpline spline=ts_bspline_init();
    tsDeBoorNet net=ts_deboornet_init();
    const tsReal control[4]={0,0,4,8};
    assert(ts_bspline_new(2,2,1,TS_CLAMPED,&spline,NULL)==TS_SUCCESS);
    assert(ts_bspline_set_control_points(&spline,control,NULL)==TS_SUCCESS);
    assert(ts_bspline_eval(&spline,0.25,&net,NULL)==TS_SUCCESS);
    const tsReal *point=ts_deboornet_result_ptr(&net);
    assert(fabs(point[0]-1)<1e-12 && fabs(point[1]-2)<1e-12);
    ts_deboornet_free(&net);
    ts_bspline_free(&spline);
    puts("spline(0.25) = (1, 2)");
    return 0;
}
