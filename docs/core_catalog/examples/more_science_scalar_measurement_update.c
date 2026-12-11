#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "fixkalman.h"

int main(void)
{
    kalman16_t filter;
    kalman16_observation_t observation;
    kalman_filter_initialize(&filter,1,0);
    kalman_observation_initialize(&observation,1,1);
    filter.x.data[0][0]=10*fix16_one;filter.P.data[0][0]=4*fix16_one;
    observation.z.data[0][0]=14*fix16_one;observation.H.data[0][0]=fix16_one;
    observation.R.data[0][0]=4*fix16_one;
    kalman_correct(&filter,&observation);
    assert(filter.x.errors==0 && filter.P.errors==0);
    assert(fabs(fix16_to_dbl(filter.x.data[0][0])-12)<0.001);
    assert(fabs(fix16_to_dbl(filter.P.data[0][0])-2)<0.001);
    puts("Kalman estimate = 12; variance = 2");
    return 0;
}
