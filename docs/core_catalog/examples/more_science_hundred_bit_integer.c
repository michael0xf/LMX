#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "tommath.h"

int main(void)
{
    mp_int value;
    char text[32];
    assert(mp_init(&value)==MP_OKAY);
    assert(mp_2expt(&value,100)==MP_OKAY);
    assert(mp_to_radix(&value,text,sizeof text,NULL,10)==MP_OKAY);
    assert(strcmp(text,"1267650600228229401496703205376")==0);
    mp_clear(&value);
    puts("2^100 = 1267650600228229401496703205376");
    return 0;
}
