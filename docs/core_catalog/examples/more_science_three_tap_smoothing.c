#include <assert.h>
#include <stdio.h>
#include <liquid/liquid.h>

int main(void)
{
    float weights[3]={0.25f,0.5f,0.25f},samples[3]={2,4,6},result;
    dotprod_rrrf filter=dotprod_rrrf_create(weights,3);
    assert(filter!=NULL);
    assert(dotprod_rrrf_execute(filter,samples,&result)==LIQUID_OK);
    assert(result==4);
    assert(dotprod_rrrf_destroy(filter)==LIQUID_OK);
    puts("three-tap smoothed sample = 4");
    return 0;
}
