#include "common.h"
#include "liblbfgs/include/lbfgs.h"

int main(void)
{
    lbfgs_parameter_t p;
    lbfgs_parameter_init(&p);
    lbfgsfloatval_t *a = lbfgs_malloc(16);
    CHECK(a);
    lbfgs_free(a);
    printf("%d", p.m);
    return 0;
}
