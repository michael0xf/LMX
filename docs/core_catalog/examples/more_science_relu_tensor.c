#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "nnablart/functions.h"

int main(void)
{
    int shape[1]={4};
    float values[4]={-2,0,3,-0.5f},result[4]={0},expected[4]={0,0,3,0};
    rt_variable_t input={0},output={0};
    input.shape.size=1;input.shape.data=shape;input.type=NN_DATA_TYPE_FLOAT;input.data=values;
    output.shape.size=1;output.shape.data=shape;output.type=NN_DATA_TYPE_FLOAT;output.data=result;
    rt_variable_t *inputs[1]={&input},*outputs[1]={&output};
    relu_local_context_t local={0};
    rt_function_t operation={0};
    operation.num_of_inputs=1;operation.inputs=inputs;
    operation.num_of_outputs=1;operation.outputs=outputs;operation.local_context=&local;
    assert(allocate_relu_local_context(&operation)==RT_FUNCTION_ERROR_NOERROR);
    assert(exec_relu(&operation)==RT_FUNCTION_ERROR_NOERROR);
    for(int i=0;i<4;++i) assert(result[i]==expected[i]);
    assert(free_relu_local_context(&operation)==RT_FUNCTION_ERROR_NOERROR);
    puts("NNabla ReLU = [0, 0, 3, 0]");
    return 0;
}
