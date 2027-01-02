#include "common.h"
#include "cminpack/include/cminpack.h"

int main(void)
{
    double x[] = {3, 4};
    printf("%.0f", enorm(2, x));
    return 0;
}
