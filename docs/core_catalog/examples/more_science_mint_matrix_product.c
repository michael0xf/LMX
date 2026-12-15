#include <assert.h>
#include <stdio.h>
#include "mint.h"

int main(void)
{
    int shape[2]={2,2};
    float av[4]={1,2,3,4},bv[4]={2,0,1,2},expected[4]={4,4,10,8};
    mt_tensor *a=mt_tensor_alloc_values(shape,2,av),*b=mt_tensor_alloc_values(shape,2,bv);
    assert(a && b);
    mt_tensor *out=mt_matmul(a,b);
    assert(out!=NULL);
    assert(out->ndim==2 && out->shape[0]==2 && out->shape[1]==2);
    for(int i=0;i<4;++i) assert(out->data[i]==expected[i]);
    mt_tensor_free(out);mt_tensor_free(b);mt_tensor_free(a);
    puts("matrix product = [[4, 4], [10, 8]]");
    return 0;
}
