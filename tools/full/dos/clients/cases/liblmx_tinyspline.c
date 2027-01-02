#include "common.h"
#include "tinyspline/src/tinyspline.h"

int main(void)
{
    tsBSpline s;
    tsStatus st;
    CHECK(!ts_bspline_new(4, 2, 3, 1, &s, &st));
    printf("%d %d", (int)ts_bspline_degree(&s), (int)ts_bspline_num_control_points(&s));
    ts_bspline_free(&s);
    return 0;
}
