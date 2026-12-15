#include <assert.h>
#include <stdio.h>
#include "tomfloat.h"

int main(void)
{
    mp_float one,epsilon,sum,difference;
    assert(mpf_init(&one,256)==MP_OKAY && mpf_init(&epsilon,256)==MP_OKAY);
    assert(mpf_init(&sum,256)==MP_OKAY && mpf_init(&difference,256)==MP_OKAY);
    assert(mpf_const_d(&one,1)==MP_OKAY && mpf_const_d(&epsilon,1)==MP_OKAY);
    epsilon.exp-=100;
    assert(mpf_add(&one,&epsilon,&sum)==MP_OKAY);
    assert(mpf_sub(&sum,&one,&difference)==MP_OKAY);
    assert(mpf_cmp(&difference,&epsilon)==MP_EQ);
    assert(mpf_iszero(&difference)==MP_NO);
    mpf_clear(&difference);mpf_clear(&sum);mpf_clear(&epsilon);mpf_clear(&one);
    puts("LibTomFloat: 2^-100 survives addition to and subtraction from 1");
    return 0;
}
