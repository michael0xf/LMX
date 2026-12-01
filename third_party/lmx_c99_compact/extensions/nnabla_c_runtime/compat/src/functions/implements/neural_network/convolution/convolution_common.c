/* LMX transactional constructor overlay for Sony NNabla C Runtime v1.38.0.
 * Apache-2.0; original copyright/license retained in vendor/nnabla_c_runtime.
 * Validate shape arithmetic before allocating and unwind every owned list. */
#include "convolution_internal.h"
#include "../../../utilities/list.h"
#include "../../../utilities/shape.h"
#include <limits.h>
#include <stdint.h>
#include <string.h>

static int nnr_shape_product(rt_list_t s) {
  int i,n=1;
  if(s.size<0 || (s.size && !s.data))return 0;
  for(i=0;i<s.size;++i) {
    if(s.data[i]<=0 || n>INT_MAX/s.data[i])return 0;
    n*=s.data[i];
  }
  return n;
}
static void nnr_conv_cleanup(convolution_private_t *p) {
  if(!p)return;
  free_list(p->in_var.shape);free_list(p->in_var.stride);
  free_list(p->out_var.shape);free_list(p->out_var.stride);
  free_list(p->w_var.shape);free_list(p->w_var.stride);
  free_list(p->b_var.shape);free_list(p->b_var.stride);
  free_list(p->a_var.shape);free_list(p->a_var.stride);
  free_list(p->input_shape);free_list(p->kernel_shape);free_list(p->output_shape);
  free_list(p->in_position);free_list(p->out_position);
  rt_free_func(p);
}
rt_function_error_t allocate_convolution_local_context_common(rt_function_t *f,
    int x,int weight,int bias,int alpha,int y0) {
  convolution_local_context_t *c;
  convolution_private_t *p=NULL;
  rt_list_t in_shape,w_shape,out_shape;
  int spatial_dims,i,batch=1,out_channels;
  if(!f || !f->local_context)return RT_FUNCTION_ERROR_INVALID_SHAPE;
  c=f->local_context;
  if(c->data)return RT_FUNCTION_ERROR_INVALID_SHAPE;
  if(f->num_of_inputs!=bias && f->num_of_inputs!=bias+1)
    return RT_FUNCTION_ERROR_INVALID_NUM_OF_INPUTS;
  if(f->num_of_outputs!=1)return RT_FUNCTION_ERROR_INVALID_NUM_OF_OUTPUTS;
  if(!f->inputs || !f->outputs || x<0 || weight<0 || y0!=0 || x>=f->num_of_inputs ||
      weight>=f->num_of_inputs || alpha>=f->num_of_inputs)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  for(i=0;i<f->num_of_inputs;++i)
    if(!f->inputs[i] || !f->inputs[i]->data || f->inputs[i]->type>=END_OF_NN_DATA_TYPE ||
        !nnr_shape_product(f->inputs[i]->shape))return RT_FUNCTION_ERROR_INVALID_SHAPE;
  if(!f->outputs[0] || !f->outputs[0]->data || f->outputs[0]->type>=END_OF_NN_DATA_TYPE ||
      !nnr_shape_product(f->outputs[0]->shape))return RT_FUNCTION_ERROR_INVALID_SHAPE;
  in_shape=f->inputs[x]->shape;w_shape=f->inputs[weight]->shape;out_shape=f->outputs[y0]->shape;
  if(c->base_axis<0 || c->base_axis>=in_shape.size-1 || c->group<=0)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  spatial_dims=in_shape.size-c->base_axis-1;
  if(spatial_dims>INT_MAX-3 || w_shape.size!=spatial_dims+2 || out_shape.size!=in_shape.size ||
      c->pad.size!=spatial_dims || c->stride.size!=spatial_dims || c->dilation.size!=spatial_dims ||
      !c->pad.data || !c->stride.data || !c->dilation.data)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  out_channels=w_shape.data[0];
  if(in_shape.data[c->base_axis]%c->group || out_channels%c->group ||
      w_shape.data[1]!=in_shape.data[c->base_axis]/c->group ||
      out_shape.data[c->base_axis]!=out_channels)return RT_FUNCTION_ERROR_INVALID_SHAPE;
  if(f->num_of_inputs>bias && nnr_shape_product(f->inputs[bias]->shape)!=out_channels)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  if(alpha>=0 && nnr_shape_product(f->inputs[alpha]->shape)!=out_channels)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  for(i=0;i<c->base_axis;++i) {
    if(out_shape.data[i]!=in_shape.data[i])return RT_FUNCTION_ERROR_INVALID_SHAPE;
    batch*=in_shape.data[i];
  }
  for(i=0;i<spatial_dims;++i) {
    int64_t kernel,span,extent;
    if(c->stride.data[i]<=0 || c->dilation.data[i]<=0 || c->pad.data[i]<0)
      return RT_FUNCTION_ERROR_INVALID_SHAPE;
    kernel=(int64_t)c->dilation.data[i]*(w_shape.data[i+2]-1)+1;
    span=(int64_t)in_shape.data[c->base_axis+1+i]+2*(int64_t)c->pad.data[i]-kernel;
    if(kernel>INT_MAX || span<0 || span>INT_MAX)return RT_FUNCTION_ERROR_INVALID_SHAPE;
    extent=span/c->stride.data[i]+1;
    if(extent!=out_shape.data[c->base_axis+1+i])return RT_FUNCTION_ERROR_INVALID_SHAPE;
  }
  p=rt_malloc_func(sizeof(*p));
  if(!p)return RT_FUNCTION_ERROR_MALLOC;
  memset(p,0,sizeof(*p));
#define NNR_LIST(field,n) do { (field)=allocate_list(n);if(!(field).data)goto nomem; }while(0)
#define NNR_STRIDES(field,shape) do { (field)=calc_contiguous_strides(shape);if(!(field).data)goto nomem; }while(0)
  NNR_LIST(p->in_var.shape,spatial_dims+3);NNR_LIST(p->out_var.shape,spatial_dims+3);
  NNR_LIST(p->w_var.shape,spatial_dims+3);
  p->in_var.shape.data[B]=batch;p->in_var.shape.data[G]=c->group;
  p->in_var.shape.data[I]=in_shape.data[c->base_axis]/c->group;
  p->out_var.shape.data[B]=batch;p->out_var.shape.data[G]=c->group;
  p->out_var.shape.data[I]=out_channels/c->group;
  p->w_var.shape.data[KG]=c->group;p->w_var.shape.data[KO]=out_channels/c->group;
  p->w_var.shape.data[KI]=w_shape.data[1];
  for(i=0;i<spatial_dims;++i) {
    p->in_var.shape.data[i+3]=in_shape.data[c->base_axis+1+i];
    p->out_var.shape.data[i+3]=out_shape.data[c->base_axis+1+i];
    p->w_var.shape.data[i+3]=w_shape.data[i+2];
  }
  p->in_var.v=f->inputs[x];p->in_var.get=select_getter(p->in_var.v);
  p->out_var.v=f->outputs[y0];p->out_var.get=select_getter(p->out_var.v);p->out_var.set=select_setter(p->out_var.v);
  p->w_var.v=f->inputs[weight];p->w_var.get=select_getter(p->w_var.v);
  NNR_STRIDES(p->in_var.stride,p->in_var.shape);NNR_STRIDES(p->out_var.stride,p->out_var.shape);
  NNR_STRIDES(p->w_var.stride,p->w_var.shape);
  if(f->num_of_inputs>bias) {
    p->b_var.v=f->inputs[bias];p->b_var.get=select_getter(p->b_var.v);
    NNR_LIST(p->b_var.shape,2);p->b_var.shape.data[KG]=c->group;p->b_var.shape.data[KO]=out_channels/c->group;
    NNR_STRIDES(p->b_var.stride,p->b_var.shape);
  }
  if(alpha>=0) {
    p->a_var.v=f->inputs[alpha];p->a_var.get=select_getter(p->a_var.v);
    NNR_LIST(p->a_var.shape,2);p->a_var.shape.data[KG]=c->group;p->a_var.shape.data[KO]=out_channels/c->group;
    NNR_STRIDES(p->a_var.stride,p->a_var.shape);
  }
  p->spatial_dims=spatial_dims;
  NNR_LIST(p->input_shape,spatial_dims);NNR_LIST(p->output_shape,spatial_dims);
  NNR_LIST(p->kernel_shape,spatial_dims);NNR_LIST(p->in_position,spatial_dims);NNR_LIST(p->out_position,spatial_dims);
  for(i=0;i<spatial_dims;++i) {
    p->input_shape.data[i]=p->in_var.shape.data[i+3];p->output_shape.data[i]=p->out_var.shape.data[i+3];
    p->kernel_shape.data[i]=p->w_var.shape.data[i+3];
  }
  c->data=p;
  return RT_FUNCTION_ERROR_NOERROR;
nomem:
  nnr_conv_cleanup(p);
  return RT_FUNCTION_ERROR_MALLOC;
#undef NNR_LIST
#undef NNR_STRIDES
}
rt_function_error_t free_convolution_local_context_common(rt_function_t *f) {
  convolution_local_context_t *c;
  if(!f || !f->local_context)return RT_FUNCTION_ERROR_NOERROR;
  c=f->local_context;
  nnr_conv_cleanup(c->data);c->data=NULL;
  return RT_FUNCTION_ERROR_NOERROR;
}
