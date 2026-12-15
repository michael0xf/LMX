#ifndef LMX_WORKED_SCIENCE_LINE_RESIDUAL_H
#define LMX_WORKED_SCIENCE_LINE_RESIDUAL_H
/* Residuals for y = intercept + slope*x at the four points (i, 1+2*i). */
static int more_science_line_residual(int m, int n, double *p, double *residual,
                                      double **derivatives, void *data)
{
    (void)n; (void)derivatives; (void)data;
    for (int i = 0; i < m; ++i) residual[i] = p[0] + p[1]*i - (1 + 2*i);
    return 0;
}
#endif
