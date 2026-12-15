/* Tiny Affine -> ReLU -> Softmax inference, no external model/toolchain. */
#include <nnablart/runtime.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

int main(void) {
  int vector_shape[]={2}, matrix_shape[]={2,2};
  /* Native runtime Affine stores one contiguous weight row per output. */
  float x[]={2.0f,-1.0f}, w[]={1.0f,-0.5f,0.5f,2.0f}, b[]={0.5f,1.0f};
  float dense[2]={0}, activated[2]={0}, probability[2]={0};
  rt_variable_t input={{1,vector_shape},NN_DATA_TYPE_FLOAT,0,0,x};
  rt_variable_t weight={{2,matrix_shape},NN_DATA_TYPE_FLOAT,0,0,w};
  rt_variable_t bias={{1,vector_shape},NN_DATA_TYPE_FLOAT,0,0,b};
  rt_variable_t a={{1,vector_shape},NN_DATA_TYPE_FLOAT,0,0,dense};
  rt_variable_t r={{1,vector_shape},NN_DATA_TYPE_FLOAT,0,0,activated};
  rt_variable_t y={{1,vector_shape},NN_DATA_TYPE_FLOAT,0,0,probability};
  rt_variable_t *affine_inputs[]={&input,&weight,&bias},*affine_outputs[]={&a};
  rt_variable_t *relu_inputs[]={&a},*relu_outputs[]={&r};
  rt_variable_t *softmax_inputs[]={&r},*softmax_outputs[]={&y};
  affine_local_context_t affine_context={0,0};
  relu_local_context_t relu_context={0,0};
  softmax_local_context_t softmax_context={0,0};
  rt_function_t affine={3,affine_inputs,1,affine_outputs,0,0,&affine_context};
  rt_function_t relu={1,relu_inputs,1,relu_outputs,0,0,&relu_context};
  rt_function_t softmax={1,softmax_inputs,1,softmax_outputs,0,0,&softmax_context};
  int ok=0;
  if(allocate_affine_local_context(&affine)!=0)return 1;
  if(allocate_relu_local_context(&relu)!=0)goto cleanup_affine;
  if(allocate_softmax_local_context(&softmax)!=0)goto cleanup_relu;
  if(affine.exec_func(&affine)==0 && relu.exec_func(&relu)==0 && softmax.exec_func(&softmax)==0) {
    printf("NNabla CPU probabilities: %.8f %.8f\n",probability[0],probability[1]);
    ok=fabsf(probability[0]-0.95257413f)<1e-6f && fabsf(probability[1]-0.04742587f)<1e-6f;
  }
  free_softmax_local_context(&softmax);
cleanup_relu:
  free_relu_local_context(&relu);
cleanup_affine:
  free_affine_local_context(&affine);
  return ok?0:1;
}
