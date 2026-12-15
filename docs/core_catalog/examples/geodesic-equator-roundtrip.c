#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "geodesic.h"

int main(void) {
    struct geod_geodesic earth;
    double distance, bearing, end_bearing, latitude, longitude;
    geod_init(&earth, 6378137.0, 1.0 / 298.257223563);
    geod_inverse(&earth, 0,0, 0,1, &distance,&bearing,&end_bearing);
    assert(fabs(distance - 111319.49079327357) < 1e-6);
    assert(fabs(bearing - 90.0) < 1e-12);
    geod_direct(&earth, 0,0, bearing,distance, &latitude,&longitude,&end_bearing);
    assert(fabs(latitude) < 1e-12 && fabs(longitude - 1.0) < 1e-12);
    puts("equatorial distance = 111319.491 m; endpoint = (0, 1)");
    return 0;
}
