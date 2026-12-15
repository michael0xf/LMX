#include <nnablart/functions.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>

#define CHECK(x) do { if(!(x)) {fprintf(stderr,"FAIL %d: %s\n",__LINE__,#x);return 1;} } while(0)
static int softmax_case(int axis) {
  int shape[3]={2,3,4}; float x[24], saved[24], y[24];
  rt_variable_t vx={0},vy={0};rt_variable_t *in[1]={&vx},*out[1]={&vy};
  rt_function_t f={0};softmax_local_context_t c={0};
  int inner=1,outer=1,i,j,k,repeat;
  for(i=0;i<24;i++) x[i]=10000.0f+(float)((i*7)%17-8)*0.125f;
  memcpy(saved,x,sizeof x);
  for(i=0;i<axis;i++)outer*=shape[i];
  for(i=axis+1;i<3;i++)inner*=shape[i];
  vx.shape.size=vy.shape.size=3;vx.shape.data=vy.shape.data=shape;
  vx.type=vy.type=NN_DATA_TYPE_FLOAT;vx.data=x;vy.data=y;
  c.axis=axis;f.num_of_inputs=f.num_of_outputs=1;f.inputs=in;f.outputs=out;f.local_context=&c;
  CHECK(allocate_softmax_local_context(&f)==RT_FUNCTION_ERROR_NOERROR);
  for(repeat=0;repeat<3;repeat++) {
    CHECK(f.exec_func(&f)==RT_FUNCTION_ERROR_NOERROR);
    for(i=0;i<outer;i++)for(j=0;j<inner;j++) {
      double sum=0,m=-1e100,observed=0;
      for(k=0;k<shape[axis];k++){int n=(i*shape[axis]+k)*inner+j;if(x[n]>m)m=x[n];}
      for(k=0;k<shape[axis];k++){int n=(i*shape[axis]+k)*inner+j;sum+=exp((double)x[n]-m);}
      for(k=0;k<shape[axis];k++) {
        int n=(i*shape[axis]+k)*inner+j;double expected=exp((double)x[n]-m)/sum;
        CHECK(fabs(y[n]-expected)<2e-7);observed+=y[n];
      }
      CHECK(fabs(observed-1)<3e-7);
    }
    CHECK(memcmp(saved,x,sizeof x)==0);
  }
  CHECK(free_softmax_local_context(&f)==RT_FUNCTION_ERROR_NOERROR);return 0;
}
static int conv_case(int mixed) {
  enum{N=2,C=4,H=4,W=5,O=4,G=2,KH=2,KW=3,OH=3,OW=5};
  int xs[4]={N,C,H,W},ws[4]={O,C/G,KH,KW},ys[4]={N,O,OH,OW},bs[1]={O};
  int pad[2]={1,1},stride[2]={2,1},dilation[2]={1,1};
  float x[N*C*H*W], weights[O*(C/G)*KH*KW], bias[O], y[N*O*OH*OW];
  /* Pad storage so the old dispatch defect yields a numerical mismatch rather
     than an unrelated out-of-bounds read in an uninstrumented review build. */
  union {float alignment; int8_t data[sizeof x];} quant;
  rt_variable_t vx={0},vw={0},vb={0},vy={0};
  rt_variable_t *in[3]={&vx,&vw,&vb},*out[1]={&vy};
  rt_function_t f={0};convolution_local_context_t c={0};
  int n,oc,oy,ox,ic,ky,kx,i;
  memset(&quant,0,sizeof quant);
  for(i=0;i<N*C*H*W;i++) {quant.data[i]=(int8_t)((i*13)%19-9);x[i]=quant.data[i]*0.25f;}
  for(i=0;i<O*(C/G)*KH*KW;i++) weights[i]=(float)((i*3)%11-5)*0.125f;
  for(i=0;i<O;i++)bias[i]=(float)(i-1)*0.5f;
  vx.shape.size=vw.shape.size=vy.shape.size=4;vb.shape.size=1;
  vx.shape.data=xs;vw.shape.data=ws;vy.shape.data=ys;vb.shape.data=bs;
  vx.type=mixed?NN_DATA_TYPE_INT8:NN_DATA_TYPE_FLOAT;vw.type=vb.type=vy.type=NN_DATA_TYPE_FLOAT;
  vx.fp_pos=2;vx.coefficient=0.25f;
  vx.data=mixed?(void*)quant.data:(void*)x;vw.data=weights;vb.data=bias;vy.data=y;
  c.base_axis=1;c.group=G;c.pad.size=c.stride.size=c.dilation.size=2;
  c.pad.data=pad;c.stride.data=stride;c.dilation.data=dilation;
  f.num_of_inputs=3;f.inputs=in;f.num_of_outputs=1;f.outputs=out;f.local_context=&c;
  CHECK(allocate_convolution_local_context(&f)==RT_FUNCTION_ERROR_NOERROR);
  CHECK(f.exec_func(&f)==RT_FUNCTION_ERROR_NOERROR);
  for(n=0;n<N;n++)for(oc=0;oc<O;oc++)for(oy=0;oy<OH;oy++)for(ox=0;ox<OW;ox++) {
    double expected=bias[oc];
    for(ic=0;ic<C/G;ic++)for(ky=0;ky<KH;ky++)for(kx=0;kx<KW;kx++) {
      int iy=oy*2+ky-1,ix=ox+kx-1,channel=(oc/(O/G))*(C/G)+ic;
      if(iy>=0&&iy<H&&ix>=0&&ix<W)
        expected+=x[((n*C+channel)*H+iy)*W+ix]*weights[((oc*(C/G)+ic)*KH+ky)*KW+kx];
    }
    i=((n*O+oc)*OH+oy)*OW+ox;
    if(!isfinite(y[i]) || fabs(y[i]-expected)>1e-6) {
      fprintf(stderr,"conv mixed=%d index=%d actual=%g expected=%g\n",mixed,i,y[i],expected);
      free_convolution_local_context(&f);return 1;
    }
  }
  CHECK(free_convolution_local_context(&f)==RT_FUNCTION_ERROR_NOERROR);return 0;
}
int main(int argc,char **argv) {
  (void)argv;
  if(argc>1)return conv_case(1);
  if(softmax_case(0)||softmax_case(1)||softmax_case(2)||conv_case(0))return 1;
  puts("float softmax all axes and grouped batched convolution PASS");return 0;
}
