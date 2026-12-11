#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "lmx_static_embeddings.h"

int main(void)
{
    const float values[4]={3,0,0,3};
    const uint32_t ids[2]={0,1};
    const lmx_embedding_table table={values,4,2,2};
    float out[2];
    assert(lmx_static_embeddings_encode_ids(&table,ids,2,1,out,2)==LMX_EMBEDDING_OK);
    assert(fabsf(out[0]-0.7071067811865475f)<1e-6f);
    assert(fabsf(out[1]-out[0])<1e-6f);
    assert(fabsf(out[0]*out[0]+out[1]*out[1]-1)<1e-6f);
    puts("normalized mean = [1/sqrt(2), 1/sqrt(2)]");
    return 0;
}
