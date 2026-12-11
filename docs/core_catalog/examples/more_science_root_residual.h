#ifndef LMX_WORKED_SCIENCE_ROOT_RESIDUAL_H
#define LMX_WORKED_SCIENCE_ROOT_RESIDUAL_H
static int more_science_root_residual(void *data, int n, const double *x,
                                     double *residual, int iflag)
{
    (void)data; (void)n; (void)iflag;
    residual[0] = x[0]*x[0] - 2.0;
    return 0;
}
#endif
