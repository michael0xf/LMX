/* LMX transactional Depthwise overlay for Sony NNabla C Runtime, Apache-2.0.
 * Reuse the checked ordinary convolution constructor; preserve multiplier and
 * caller tensor metadata, and adapt context through real C objects. */
#include "convolution_internal.h"
#include "../../../utilities/list.h"
#include <limits.h>
#include <stdint.h>
#include <string.h>

static void nnr_depthwise_context(convolution_local_context_t *to,
    const depthwise_convolution_local_context_t *from,int group) {
  memset(to,0,sizeof(*to));
  to->data=from->data;to->base_axis=from->base_axis;to->pad=from->pad;
  to->stride=from->stride;to->dilation=from->dilation;to->group=group;
}
static rt_function_error_t nnr_depthwise_forward(rt_function_t *f,int generic) {
  depthwise_convolution_local_context_t *c=f->local_context;
  convolution_local_context_t view;
  rt_function_t function=*f;
  nnr_depthwise_context(&view,c,f->inputs[0]->shape.data[c->base_axis]);
  function.local_context=&view;
  return generic?exec_convolution_generic(&function):exec_convolution(&function);
}
static rt_function_error_t nnr_depthwise_generic(rt_function_t *f) {
  return nnr_depthwise_forward(f,1);
}
rt_function_error_t allocate_depthwise_convolution_local_context(rt_function_t *f) {
  depthwise_convolution_local_context_t *c;
  convolution_local_context_t view;
  rt_variable_t weight;
  rt_variable_t *inputs[3];
  rt_function_t function;
  rt_function_error_t result;
  rt_list_t normalized;
  convolution_private_t *p;
  int channels,spatial,i,all_float=1;
  if(!f || !f->local_context)return RT_FUNCTION_ERROR_INVALID_SHAPE;
  c=f->local_context;
  if(c->data)return RT_FUNCTION_ERROR_INVALID_SHAPE;
  if(f->num_of_inputs!=2 && f->num_of_inputs!=3)return RT_FUNCTION_ERROR_INVALID_NUM_OF_INPUTS;
  if(f->num_of_outputs!=1)return RT_FUNCTION_ERROR_INVALID_NUM_OF_OUTPUTS;
  if(!f->inputs || !f->outputs || !f->inputs[0] || !f->inputs[1] || !f->outputs[0] ||
      !f->inputs[0]->shape.data || !f->inputs[1]->shape.data ||
      c->base_axis<0 || c->base_axis>=f->inputs[0]->shape.size-1 || c->multiplier<=0)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  channels=f->inputs[0]->shape.data[c->base_axis];
  spatial=f->inputs[0]->shape.size-c->base_axis-1;
  if(channels<=0 || channels>INT_MAX/c->multiplier || f->inputs[1]->shape.size!=spatial+1 ||
      f->inputs[1]->shape.data[0]!=channels*c->multiplier || spatial>INT_MAX-2)
    return RT_FUNCTION_ERROR_INVALID_SHAPE;
  normalized=allocate_list(spatial+2);
  if(!normalized.data)return RT_FUNCTION_ERROR_MALLOC;
  normalized.data[0]=f->inputs[1]->shape.data[0];normalized.data[1]=1;
  for(i=0;i<spatial;++i)normalized.data[i+2]=f->inputs[1]->shape.data[i+1];
  weight=*f->inputs[1];weight.shape=normalized;
  inputs[0]=f->inputs[0];inputs[1]=&weight;
  if(f->num_of_inputs==3)inputs[2]=f->inputs[2];
  function=*f;function.inputs=inputs;
  nnr_depthwise_context(&view,c,channels);function.local_context=&view;
  result=allocate_convolution_local_context_common(&function,0,1,2,-1,0);
  free_list(normalized);
  if(result!=RT_FUNCTION_ERROR_NOERROR)return result;
  c->data=view.data;
  p=c->data;
  p->w_var.v=f->inputs[1]; /* Temporary shape view must never escape. */
  for(i=0;i<f->num_of_inputs;++i)if(f->inputs[i]->type!=NN_DATA_TYPE_FLOAT)all_float=0;
  if(f->outputs[0]->type!=NN_DATA_TYPE_FLOAT)all_float=0;
  f->exec_func=all_float?exec_depthwise_convolution:nnr_depthwise_generic;
  return RT_FUNCTION_ERROR_NOERROR;
}
rt_function_error_t free_depthwise_convolution_local_context(rt_function_t *f) {
  depthwise_convolution_local_context_t *c;
  convolution_local_context_t view;
  rt_function_t function;
  if(!f || !f->local_context)return RT_FUNCTION_ERROR_NOERROR;
  c=f->local_context;function=*f;
  nnr_depthwise_context(&view,c,1);function.local_context=&view;
  free_convolution_local_context_common(&function);c->data=NULL;
  return RT_FUNCTION_ERROR_NOERROR;
}
rt_function_error_t exec_depthwise_convolution(rt_function_t *f) {
  return nnr_depthwise_forward(f,0);
}
