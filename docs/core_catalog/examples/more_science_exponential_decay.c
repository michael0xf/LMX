#include <assert.h>
#include <stdio.h>
#include <math.h>
#include <string.h>
#include "lsoda.h"
#include "more_science_decay_derivative.h"

int main(void)
{
    struct lsoda_context_t context={0};
    struct lsoda_opt_t options={0};
    double rtol[1]={1e-9},atol[1]={1e-11},state[1]={1},time=0;
    context.function=more_science_decay_derivative;context.neq=1;context.state=1;
    options.itask=1;options.rtol=rtol;options.atol=atol;
    assert(lsoda_prepare(&context,&options));
    assert(lsoda(&context,state,&time,2)==2);
    assert(context.state==2 && time==2);
    assert(fabs(state[0]-exp(-2.0))<2e-9);
    lsoda_free(&context);
    puts("y(2) = exp(-2) within 2e-9");
    return 0;
}
