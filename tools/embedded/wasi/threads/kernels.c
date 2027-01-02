#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include "tinycthread/source/tinycthread.h"
#include "klib/kthread.h"
#include "kann/kann.h"
#include "cute_headers/cute_sync.h"

static int square(void *ptr) {
    int x=*(int*)ptr;
    return x*x;
}
int thread_square(int x) {
    int out=-1;
    thrd_t t;
    if (x < -46340 || x > 46340 || thrd_create(&t, square, &x)!=thrd_success) return -1;
    return thrd_join(t,&out)==thrd_success ? out : -1;
}
struct batch {
    double *data;
    cute_atomic_int_t count;
};
static void visit(void *ctx,long i,int lane) {
    struct batch *b=ctx;
    b->data[i]*=b->data[i];
    cute_atomic_add(&b->count,1);
}
int thread_squares(double *data,int n) {
    struct batch b={.data=data};
    cute_atomic_set(&b.count,0);
    kt_for(2,visit,&b,n);
    return cute_atomic_get(&b.count);
}
int batch_cost(float *x,float *y,int count,float *out) {
    if (count<2 || count>4096) return -1;
    kann_t *a=kann_new(kann_layer_cost(kann_layer_input(1),1,KANN_C_MSE),0);
    if (!a) return -1;
    kann_set_batch_size(a,count);
    kann_feed_bind(a,KANN_F_IN,0,&x);
    kann_feed_bind(a,KANN_F_TRUTH,0,&y);
    out[0]=kann_cost(a,0,1);
    kann_mt(a,2,count);
    if (!a->mt) { kann_delete(a); return -1; }
    out[1]=kann_cost(a,0,1);
    kann_delete(a);
    return 0;
}
