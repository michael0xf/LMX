#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "Tinn.h"

int main(void)
{
    Tinn net=xtbuild(1,1,1);
    assert(net.w && net.b && net.h && net.o);
    net.w[0]=0.5f;net.x[0]=2;net.b[0]=0;net.b[1]=-1;
    const float input[1]={2};
    const float *out=xtpredict(net,input);
    double hidden=1/(1+exp(-1.0));
    double expected=1/(1+exp(-(2*hidden-1)));
    assert(fabs(net.h[0]-hidden)<1e-6);
    assert(fabs(out[0]-expected)<1e-6);
    xtfree(net);
    puts("hidden = 0.731059; output = 0.613516");
    return 0;
}
