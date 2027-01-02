#include "common.h"
#include "geodesic/src/geodesic.h"

int main(void)
{
    struct geod_geodesic g;
    double d;
    geod_init(&g, 1, 0);
    geod_inverse(&g, 0, 0, 0, 90, &d, 0, 0);
    printf("%.6f", d);
    return 0;
}
