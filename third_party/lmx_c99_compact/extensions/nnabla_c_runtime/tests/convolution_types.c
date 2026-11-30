#include <nnablart/functions.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define CHECK(x) do { if(!(x)) {fprintf(stderr,"FAIL %d: %s\n",__LINE__,#x);return 1;} } while(0)
#define DEFINE_CASE(BITS, DTYPE) \
static int check##BITS(int with_bias, int upscale) { \
  int xs[4]={1,1,2,2}, ws[4]={1,1,1,1}, bs[1]={1}, pad[2]={0,0}, ones[2]={1,1}; \
  int##BITS##_t x[4]={4,8,-4,-8}, weight=4, bias=8, y[4]={0}; \
  int##BITS##_t saved[4]; \
  rt_variable_t vx={0},vw={0},vb={0},vy={0}; \
  rt_variable_t *in[3]={&vx,&vw,&vb},*out[1]={&vy}; \
  rt_function_t f={0};convolution_local_context_t c={0}; \
  int i,repeat; \
  if(upscale){x[0]=1;x[1]=2;x[2]=-1;x[3]=-2;weight=1;bias=1;} \
  memcpy(saved,x,sizeof x); \
  vx.shape.size=vw.shape.size=vy.shape.size=4;vb.shape.size=1; \
  vx.shape.data=vy.shape.data=xs;vw.shape.data=ws;vb.shape.data=bs; \
  vx.type=vw.type=vb.type=vy.type=DTYPE; \
  vx.fp_pos=vw.fp_pos=upscale?0:2;vb.fp_pos=upscale?0:3;vy.fp_pos=upscale?4:2; \
  vx.coefficient=vw.coefficient=upscale?1.0f:0.25f; \
  vb.coefficient=upscale?1.0f:0.125f;vy.coefficient=upscale?0.0625f:0.25f; \
  vx.data=x;vw.data=&weight;vb.data=&bias;vy.data=y; \
  c.base_axis=1;c.group=1;c.pad.size=c.stride.size=c.dilation.size=2; \
  c.pad.data=pad;c.stride.data=c.dilation.data=ones; \
  f.num_of_inputs=with_bias?3:2;f.inputs=in;f.num_of_outputs=1;f.outputs=out;f.local_context=&c; \
  CHECK(allocate_convolution_local_context(&f)==RT_FUNCTION_ERROR_NOERROR); \
  for(repeat=0;repeat<4;repeat++){ \
    CHECK(f.exec_func(&f)==RT_FUNCTION_ERROR_NOERROR); \
    for(i=0;i<4;i++){ \
      int expected=upscale ? saved[i]*16 + (with_bias?16:0) : saved[i] + (with_bias?4:0); \
      if(y[i]!=expected)fprintf(stderr,"bits=%d bias=%d upscale=%d repeat=%d index=%d actual=%d expected=%d\n",BITS,with_bias,upscale,repeat,i,y[i],expected); \
      CHECK(y[i]==expected); \
    } \
    CHECK(memcmp(x,saved,sizeof x)==0); \
    CHECK(weight==(upscale?1:4));CHECK(bias==(upscale?1:8)); \
  } \
  CHECK(free_convolution_local_context(&f)==RT_FUNCTION_ERROR_NOERROR);return 0; \
}
DEFINE_CASE(8, NN_DATA_TYPE_INT8)
DEFINE_CASE(16, NN_DATA_TYPE_INT16)
int main(void) {
  int b,u;
  for(b=0;b<2;b++)for(u=0;u<2;u++)if(check8(b,u)||check16(b,u))return 1;
  puts("fixed convolution: 8/16-bit, bias/no-bias, repeat, upscale PASS");return 0;
}
