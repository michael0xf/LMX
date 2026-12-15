#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "geodesic.h"

int main(void) {
    const double radius = 6371000.0, pi = 3.14159265358979323846;
    struct geod_geodesic sphere;
    struct geod_polygon triangle;
    double area, perimeter;
    geod_init(&sphere, radius, 0.0);
    geod_polygon_init(&triangle, 0);
    geod_polygon_addpoint(&sphere, &triangle, 0,0);
    geod_polygon_addpoint(&sphere, &triangle, 0,90);
    geod_polygon_addpoint(&sphere, &triangle, 90,0);
    unsigned vertices = geod_polygon_compute(&sphere, &triangle, 0,1, &area,&perimeter);
    assert(vertices == 3);
    assert(fabs(area / (0.5 * pi * radius * radius) - 1.0) < 1e-12);
    assert(fabs(perimeter / (1.5 * pi * radius) - 1.0) < 1e-12);
    puts("vertices = 3; area = pi*R^2/2; perimeter = 3*pi*R/2");
    return 0;
}
