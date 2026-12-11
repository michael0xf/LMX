#include <assert.h>
#include <stdio.h>
#include "erfa.h"

int main(void)
{
    double base, day, fraction;
    int year,month,date;
    assert(eraCal2jd(2000,1,1,&base,&day)==0);
    assert(base+day==2451544.5);
    assert(eraJd2cal(base,day,&year,&month,&date,&fraction)==0);
    assert(year==2000 && month==1 && date==1 && fraction==0);
    puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed");
    return 0;
}
