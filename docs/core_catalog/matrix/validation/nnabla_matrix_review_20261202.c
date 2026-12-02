/* Native counterexamples for actual bundled BatchMatmul. No vendor mutation. */
#include <nnablart/functions.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void *(*rt_malloc_func)(size_t) = malloc;
void (*rt_free_func)(void *) = free;
static int failures;
static void record(const char *name, int ok, float value) {
    printf("{\"case\":\"%s\",\"pass\":%s,\"value\":%.9g}\n",
           name, ok ? "true" : "false", value);
    failures += !ok;
}

static void run_case(int transposed, int mismatched_batch) {
    int sa[4] = {2,3,2,2}, sb[4] = {3,2,2,2}, sy[4] = {2,3,2,2};
    float a[24]={0}, b[24]={0}, y[24]={0}, saved[24];
    rt_variable_t va={0},vb={0},vy={0};
    rt_variable_t *in[2]={&va,&vb},*out[1]={&vy};
    rt_function_t f={0}; batch_matmul_local_context_t context={0};
    int i, n=mismatched_batch?24:4, status;
    for (i=0;i<n;++i) { a[i]=(float)(i%4+1); b[i]=(i%4==0 || i%4==3)?1:0; y[i]=0; }
    memcpy(saved,a,sizeof a);
    va.type=vb.type=vy.type=NN_DATA_TYPE_FLOAT;
    va.data=a;vb.data=b;vy.data=y;
    va.shape.size=vb.shape.size=vy.shape.size=mismatched_batch?4:2;
    va.shape.data=mismatched_batch?sa:sa+2;
    vb.shape.data=mismatched_batch?sb:sb+2;
    vy.shape.data=mismatched_batch?sy:sy+2;
    context.transpose_a=transposed; context.transpose_b=0;
    f.num_of_inputs=2;f.num_of_outputs=1;f.inputs=in;f.outputs=out;f.local_context=&context;
    status=allocate_batch_matmul_local_context(&f);
    if (mismatched_batch) {
        record("nnabla_equal_batch_products_admitted_counterexample",status==0,(float)status);
    } else if (status==0) {
        status=f.exec_func(&f);
        if (transposed) {
            record("nnabla_transpose_mutates_input_counterexample",status==0 && a[1]==3 && a[2]==2 && memcmp(a,saved,n*sizeof(float))!=0,a[1]);
        } else {
            record("nnabla_zeroed_output_one_call",status==0 && y[0]==1 && y[1]==2 && y[2]==3 && y[3]==4,y[3]);
            status=f.exec_func(&f);
            record("nnabla_repeat_accumulates_counterexample",status==0 && y[0]==2 && y[3]==8,y[3]);
            memset(y,0,n*sizeof(float));
            status=f.exec_func(&f);
            record("nnabla_explicit_reset_before_repeat",status==0 && y[0]==1 && y[3]==4,y[3]);
        }
    } else {
        record("nnabla_admission_unexpected_failure",0,(float)status);
    }
    if (context.data) free_batch_matmul_local_context(&f);
}

int main(void) {
    run_case(0,0); run_case(1,0); run_case(0,1);
    return failures != 0;
}
