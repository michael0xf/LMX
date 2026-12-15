#include <assert.h>
#include <stdio.h>
#include "nnom.h"
#include "nnom_local.h"

int main(void)
{
    const q7_t input[2]={2,4},weights[4]={3,1,-3,-1},bias[2]={0,0};
    q7_t output[2];
    local_fully_connected_q7(input,weights,2,2,0,1,bias,output,NULL);
    assert(output[0]==5 && output[1]==-5);
    local_relu_q7(output,2);
    assert(output[0]==5 && output[1]==0);
    puts("quantized dense = [5, -5]; ReLU = [5, 0]");
    return 0;
}
