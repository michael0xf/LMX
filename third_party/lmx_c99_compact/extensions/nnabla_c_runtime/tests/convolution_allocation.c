#include <nnablart/runtime.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* No linker wrapping or platform-specific hooks: test the allocator contract
 * provided by the runtime itself, including every nested constructor allocation. */
static size_t allocation_calls, fail_at, outstanding;
static void *live[128];
static int invalid_free;
static void *tracked_malloc(size_t bytes) {
  void *p; size_t i;
  ++allocation_calls;
  if (fail_at && allocation_calls == fail_at) return NULL;
  p = malloc(bytes);
  if (!p) return NULL;
  for (i=0; i<sizeof(live)/sizeof(live[0]); ++i) if (!live[i]) {
    live[i]=p; ++outstanding; return p;
  }
  free(p); return NULL;
}
static void tracked_free(void *p) {
  size_t i;
  if (!p) return;
  for (i=0; i<sizeof(live)/sizeof(live[0]); ++i) if (live[i]==p) {
    live[i]=NULL; --outstanding; free(p); return;
  }
  invalid_free=1;
}
#define CHECK(x) do { if(!(x)) { \
  fprintf(stderr,"FAIL line %d: %s (failure position %lu, outstanding %lu)\n", \
          __LINE__,#x,(unsigned long)fail_at,(unsigned long)outstanding);return 1; \
} } while(0)

typedef struct {
  int depthwise, bias;
  int xshape[4], wshape[4], yshape[4], bshape[1];
  int pad[2], stride[2], dilation[2];
  float x[27], w[24], b[6], y[24];
  rt_variable_t xvar,wvar,bvar,yvar;
  rt_variable_t *inputs[3],*outputs[1];
  convolution_local_context_t conv;
  depthwise_convolution_local_context_t depth;
  rt_function_t f;
} fixture;
static void prepare(fixture *q,int depthwise,int bias) {
  int i;
  memset(q,0,sizeof(*q));q->depthwise=depthwise;q->bias=bias;
  q->xshape[0]=q->yshape[0]=1;
  q->xshape[1]=3;q->xshape[2]=q->xshape[3]=3;
  q->yshape[1]=6;q->yshape[2]=q->yshape[3]=2;
  q->bshape[0]=6;
  q->wshape[0]=6;
  if(depthwise){q->wshape[1]=q->wshape[2]=2;}
  else{q->wshape[1]=1;q->wshape[2]=q->wshape[3]=2;}
  q->stride[0]=q->stride[1]=q->dilation[0]=q->dilation[1]=1;
  for(i=0;i<27;++i)q->x[i]=1;
  for(i=0;i<24;++i)q->w[i]=1;
  for(i=0;i<6;++i)q->b[i]=(float)(i+1);
  q->xvar.shape.size=q->yvar.shape.size=4;
  q->wvar.shape.size=depthwise?3:4;q->bvar.shape.size=1;
  q->xvar.shape.data=q->xshape;q->wvar.shape.data=q->wshape;
  q->bvar.shape.data=q->bshape;q->yvar.shape.data=q->yshape;
  q->xvar.type=q->wvar.type=q->bvar.type=q->yvar.type=NN_DATA_TYPE_FLOAT;
  q->xvar.data=q->x;q->wvar.data=q->w;q->bvar.data=q->b;q->yvar.data=q->y;
  q->inputs[0]=&q->xvar;q->inputs[1]=&q->wvar;q->inputs[2]=&q->bvar;
  q->outputs[0]=&q->yvar;
  q->conv.base_axis=q->depth.base_axis=1;
  q->conv.group=3;q->depth.multiplier=2;
  q->conv.pad.size=q->conv.stride.size=q->conv.dilation.size=2;
  q->depth.pad.size=q->depth.stride.size=q->depth.dilation.size=2;
  q->conv.pad.data=q->depth.pad.data=q->pad;
  q->conv.stride.data=q->depth.stride.data=q->stride;
  q->conv.dilation.data=q->depth.dilation.data=q->dilation;
  q->f.num_of_inputs=bias?3:2;q->f.inputs=q->inputs;
  q->f.num_of_outputs=1;q->f.outputs=q->outputs;
  q->f.local_context=depthwise?(void*)&q->depth:(void*)&q->conv;
}
static void *private_data(fixture *q){return q->depthwise?q->depth.data:q->conv.data;}
static int construct(fixture *q){return q->depthwise?allocate_depthwise_convolution_local_context(&q->f):allocate_convolution_local_context(&q->f);}
static int destroy(fixture *q){return q->depthwise?free_depthwise_convolution_local_context(&q->f):free_convolution_local_context(&q->f);}
static int check_result(fixture *q) {
  int i;
  CHECK(q->f.exec_func!=NULL);
  CHECK(q->f.exec_func(&q->f)==RT_FUNCTION_ERROR_NOERROR);
  for(i=0;i<24;++i)CHECK(q->y[i]==4.0f+(q->bias?q->b[i/4]:0.0f));
  for(i=0;i<27;++i)CHECK(q->x[i]==1.0f);
  for(i=0;i<24;++i)CHECK(q->w[i]==1.0f);
  return 0;
}
static int sweep(int depthwise,int bias,size_t *tested_positions) {
  fixture q;size_t count,i;
  prepare(&q,depthwise,bias);
  allocation_calls=0;fail_at=0;
  CHECK(construct(&q)==RT_FUNCTION_ERROR_NOERROR);
  count=allocation_calls;CHECK(count>1);
  CHECK(check_result(&q)==0);
  CHECK(destroy(&q)==RT_FUNCTION_ERROR_NOERROR);
  CHECK(!private_data(&q) && !outstanding && !invalid_free);
  for(i=1;i<=count;++i) {
    prepare(&q,depthwise,bias);allocation_calls=0;fail_at=i;
    CHECK(construct(&q)!=RT_FUNCTION_ERROR_NOERROR);
    CHECK(allocation_calls>=i);
    CHECK(!private_data(&q) && !outstanding && !invalid_free);
    CHECK(q.depth.multiplier==2 && q.conv.group==3);
    CHECK(destroy(&q)==RT_FUNCTION_ERROR_NOERROR);
    CHECK(!private_data(&q) && !outstanding && !invalid_free);
    /* The very same callable/local context is reusable after failure. */
    fail_at=0;allocation_calls=0;
    CHECK(construct(&q)==RT_FUNCTION_ERROR_NOERROR);
    CHECK(check_result(&q)==0);
    CHECK(destroy(&q)==RT_FUNCTION_ERROR_NOERROR);
    CHECK(!private_data(&q) && !outstanding && !invalid_free);
  }
  *tested_positions+=count;
  printf("constructor=%s bias=%d: %lu failure positions, cleanup/retry PASS\n",
         depthwise?"depthwise":"convolution",bias,(unsigned long)count);
  return 0;
}
static int invalid_parameters(void) {
  fixture q;int which;
  for(which=0;which<5;++which) {
    prepare(&q,which>=3,1);
    if(which==0)q.conv.group=0;
    if(which==1)q.conv.group=2; /* 3 input channels do not divide by 2. */
    if(which==2)q.stride[0]=0;
    if(which==3)q.depth.multiplier=0;
    if(which==4)q.stride[1]=0;
    fail_at=0;allocation_calls=0;
    CHECK(construct(&q)!=RT_FUNCTION_ERROR_NOERROR);
    CHECK(!private_data(&q) && !outstanding && !invalid_free);
    CHECK(destroy(&q)==RT_FUNCTION_ERROR_NOERROR);
    CHECK(!outstanding && !invalid_free);
  }
  return 0;
}
int main(void) {
  size_t tested_positions=0;int d,b;
  rt_set_malloc(tracked_malloc);rt_set_free(tracked_free);
  for(d=0;d<2;++d)for(b=0;b<2;++b)if(sweep(d,b,&tested_positions))return 1;
  if(invalid_parameters())return 1;
  rt_set_malloc(NULL);rt_set_free(NULL);
  printf("Convolution allocation rollback: %lu injected failures, 5 invalid inputs PASS\n",(unsigned long)tested_positions);
  return 0;
}
