#ifndef LMX_WORKED_SCIENCE_QUADRATIC_OBJECTIVE_H
#define LMX_WORKED_SCIENCE_QUADRATIC_OBJECTIVE_H
#include "lbfgs.h"
static lbfgsfloatval_t more_science_quadratic_objective(void *data,
    const lbfgsfloatval_t *x, lbfgsfloatval_t *gradient, int n,
    lbfgsfloatval_t step)
{
    (void)data; (void)n; (void)step;
    const lbfgsfloatval_t dx = x[0]-3, dy = x[1]+2;
    gradient[0] = 2*dx; gradient[1] = 2*dy;
    return dx*dx + dy*dy;
}
#endif
