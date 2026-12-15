#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "minmea.h"

int main(void)
{
    const char *sentence="$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A";
    struct minmea_sentence_rmc fix;
    assert(minmea_check(sentence,true));
    assert(minmea_parse_rmc(&fix,sentence) && fix.valid);
    assert(fabs(minmea_tocoord(&fix.latitude)-48.1173)<1e-5);
    assert(fabs(minmea_tocoord(&fix.longitude)-11.5166666667)<1e-5);
    assert(fix.time.hours==12 && fix.time.minutes==35 && fix.time.seconds==19);
    puts("GPS = 48.117300, 11.516667; time = 12:35:19");
    return 0;
}
