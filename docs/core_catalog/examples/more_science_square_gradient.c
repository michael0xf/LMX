#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "kann.h"

int main(void)
{
    kad_node_t *x=kann_new_scalar(KAD_VAR,3);
    assert(x!=NULL);
    float gradient=0; x->g=&gradient;
    kad_node_t *y=kad_mul(x,x);
    kad_node_t *roots[1]={y};
    int count;
    kad_node_t **graph=kad_compile_array(&count,1,roots);
    assert(graph!=NULL);
    const float *value=kad_eval_at(count,graph,count-1);
    assert(value[0]==9);
    kad_grad(count,graph,count-1);
    assert(x->g[0]==6);
    free(x->x);
    kad_delete(count,graph);
    puts("y = 9; dy/dx = 6");
    return 0;
}
