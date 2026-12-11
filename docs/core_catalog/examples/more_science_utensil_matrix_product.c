#include <assert.h>
#include <stdio.h>
#include "utensil.h"

int main(void)
{
    int shape[2]={2,2};
    float av[4]={1,2,3,4},bv[4]={2,0,1,2},expected[4]={4,4,10,8};
    ut_tensor *a=ut_from_data(2,shape,av,UT_CPU),*b=ut_from_data(2,shape,bv,UT_CPU);
    assert(a && b);
    ut_tensor *out=ut_matmul(a,b);
    assert(out!=NULL);
    assert(out->shape.ndim==2 && out->shape.shape[0]==2 && out->shape.shape[1]==2);
    for(int i=0;i<4;++i) assert(out->data[i]==expected[i]);
    ut_free(out);ut_free(b);ut_free(a);
    puts("matrix product = [[4, 4], [10, 8]]");
    return 0;
}
