#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "imrat.h"

int main(void)
{
    mp_rat a=mp_rat_alloc(),b=mp_rat_alloc(),sum=mp_rat_alloc();
    assert(a && b && sum);
    char text[32];
    assert(mp_rat_set_value(a,1,6)==MP_OK);
    assert(mp_rat_set_value(b,1,3)==MP_OK);
    assert(mp_rat_add(a,b,sum)==MP_OK);
    assert(mp_rat_to_string(sum,10,text,sizeof text)==MP_OK);
    assert(strcmp(text,"1/2")==0);
    mp_rat_free(sum);mp_rat_free(b);mp_rat_free(a);
    puts("1/6 + 1/3 = 1/2");
    return 0;
}
