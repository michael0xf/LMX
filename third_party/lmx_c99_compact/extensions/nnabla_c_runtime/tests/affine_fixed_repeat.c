#include <nnablart/functions.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int checks;
#define CHECK(x) do { ++checks; if (!(x)) { \
  fprintf(stderr, "FAIL line %d: %s\n", __LINE__, #x); return 1; } } while (0)

#define DEFINE_CHECK(BITS, DTYPE) \
static int check##BITS(const char *name, int x0, int w0, int b0, \
                      unsigned xfp, unsigned wfp, unsigned bfp, unsigned yfp, \
                      int fanin, int expected, int with_bias) { \
  int xshape[2] = {1, fanin}, wshape[2] = {1, fanin}; \
  int yshape[2] = {1, 1}, bshape[1] = {1}; \
  int##BITS##_t *x = malloc((size_t)fanin * sizeof(*x)); \
  int##BITS##_t *w = malloc((size_t)fanin * sizeof(*w)); \
  int##BITS##_t b = (int##BITS##_t)b0, y = 0; \
  rt_variable_t vx = {0}, vw = {0}, vb = {0}, vy = {0}; \
  rt_variable_t *inputs[3] = {&vx, &vw, &vb}, *outputs[1] = {&vy}; \
  affine_local_context_t local = {0}; \
  rt_function_t f = {0}; \
  int i, pass; \
  CHECK(x && w); \
  for (i = 0; i < fanin; ++i) {x[i] = (int##BITS##_t)x0; w[i] = (int##BITS##_t)w0;} \
  vx.shape.size = vw.shape.size = vy.shape.size = 2; vb.shape.size = 1; \
  vx.shape.data = xshape; vw.shape.data = wshape; \
  vb.shape.data = bshape; vy.shape.data = yshape; \
  vx.type = vw.type = vb.type = vy.type = DTYPE; \
  vx.fp_pos = xfp; vw.fp_pos = wfp; vb.fp_pos = bfp; vy.fp_pos = yfp; \
  vx.coefficient = 1.0f / (1u << xfp); vw.coefficient = 1.0f / (1u << wfp); \
  vb.coefficient = 1.0f / (1u << bfp); vy.coefficient = 1.0f / (1u << yfp); \
  vx.data = x; vw.data = w; vb.data = &b; vy.data = &y; \
  local.base_axis = 1; f.num_of_inputs = with_bias ? 3 : 2; \
  f.inputs = inputs; f.num_of_outputs = 1; f.outputs = outputs; f.local_context = &local; \
  CHECK(allocate_affine_local_context(&f) == RT_FUNCTION_ERROR_NOERROR); \
  CHECK(f.exec_func != NULL); \
  for (pass = 0; pass < 3; ++pass) { \
    CHECK(f.exec_func(&f) == RT_FUNCTION_ERROR_NOERROR); \
    if (y != expected) fprintf(stderr, "%s bits=%d pass=%d actual=%d expected=%d\n", name, BITS, pass, y, expected); \
    CHECK(y == expected); CHECK(b == b0); \
    for (i = 0; i < fanin; ++i) {CHECK(x[i] == x0); CHECK(w[i] == w0);} \
  } \
  CHECK(free_affine_local_context(&f) == RT_FUNCTION_ERROR_NOERROR); \
  free(x); free(w); return 0; \
}
DEFINE_CHECK(8, NN_DATA_TYPE_INT8)
DEFINE_CHECK(16, NN_DATA_TYPE_INT16)

#define BOTH(name,x,w,b,xf,wf,bf,yf,n,expect,bias) \
  do {if(check8(name,x,w,b,xf,wf,bf,yf,n,expect,bias) || \
          check16(name,x,w,b,xf,wf,bf,yf,n,expect,bias)) return 1;} while(0)
int main(void) {
  BOTH("bias downscale repeat",4,4,8,2,2,3,2,1,8,1);
  BOTH("bias upscale",4,4,1,2,2,0,2,1,8,1);
  BOTH("negative bias toward zero",0,0,-7,2,2,3,2,1,-3,1);
  BOTH("dot product upscale",1,1,0,0,0,0,3,1,8,0);
  BOTH("negative dot product upscale",-1,1,0,0,0,0,3,1,-8,0);
  BOTH("dot product downscale",7,3,0,3,2,0,1,1,1,0);
  BOTH("negative dot product toward zero",-7,3,0,3,2,0,1,1,-1,0);
  BOTH("max product scale",1,1,0,15,15,0,0,1,0,0);
  if(check8("wide accumulator",127,127,0,0,0,0,0,140000,127,0)) return 1;
  if(check16("wide accumulator",32767,32767,0,0,0,0,0,4,32767,0)) return 1;
  if(check8("upscale saturates",1,1,0,0,0,0,15,1,127,0)) return 1;
  if(check16("upscale saturates",1,1,0,0,0,0,15,1,32767,0)) return 1;
  if(check8("negative upscale saturates",-1,1,0,0,0,0,15,1,-128,0)) return 1;
  if(check16("negative upscale saturates",-1,1,0,0,0,0,15,1,-32768,0)) return 1;
  if(check8("bias saturates",0,0,127,0,0,0,15,1,127,1)) return 1;
  if(check16("bias saturates",0,0,32767,0,0,0,15,1,32767,1)) return 1;
  printf("affine fixed repeat/rescale: %d checks passed\n", checks);
  return 0;
}
