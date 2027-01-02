#include "common.h"
#include "liblsoda/src/blas.h"

int main(void)
{
    double x[] = {0, 1, -3, 2};
    printf("%d", idamax(3, x, 1));
    return 0;
}
