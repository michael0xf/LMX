#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "TLE.h"

int main(void)
{
    char line1[]="1 00005U 58002B   00179.78495062  .00000023  00000-0  28098-4 0  4753";
    char line2[]="2 00005  34.2682 348.7242 1859667 331.7664  19.3264 10.82419157413667";
    TLE tle={0};
    double position[3],velocity[3];
    const double expected_position[3]={7022.46529266,-1400.08296755,0.03995155};
    const double expected_velocity[3]={1.893841015,6.405893759,4.534807250};
    parseLines(&tle,line1,line2);
    getRV(&tle,0,position,velocity);
    assert(tle.sgp4Error==0);
    for(int i=0;i<3;++i) {
        assert(fabs(position[i]-expected_position[i])<1e-5);
        assert(fabs(velocity[i]-expected_velocity[i])<1e-8);
    }
    puts("SGP4 epoch state matches position (km) and velocity (km/s) reference");
    return 0;
}
