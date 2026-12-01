/* LMX build overlay, based on Sony NNabla C Runtime v1.38.0.
 * Copyright 2018,2019,2020,2021 Sony Corporation.
 * Copyright 2021 Sony Group Corporation.
 * Licensed under the Apache License, Version 2.0.
 * See vendor/nnabla_c_runtime/LICENSE and this extension's README.ru.md.
 * Changes: checked allocation ordering, partial initialization cleanup,
 * initialization error propagation and indexed accessor bounds. */
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <nnablart/network.h>
#include <nnablart/runtime.h>
#include "runtime_internal.h"

void *(*rt_variable_malloc_func)(size_t size) = malloc;
void (*rt_variable_free_func)(void *ptr) = free;
void *(*rt_malloc_func)(size_t size) = malloc;
void (*rt_free_func)(void *ptr) = free;

static void *lmx_nnr_array(size_t count, size_t width) {
  void *p;
  if (!count || count > SIZE_MAX / width) return NULL;
  p = rt_malloc_func(count * width);
  if (p) memset(p, 0, count * width);
  return p;
}

rt_return_value_t rt_allocate_context(rt_context_pointer *context) {
  rt_context_t *c;
  if (!context) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  *context = NULL;
  c = lmx_nnr_array(1, sizeof(*c));
  if (!c) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  *context = c;
  return RT_RET_NOERROR;
}
void rt_set_variable_malloc(void *(*p)(size_t)) { rt_variable_malloc_func = p ? p : malloc; }
void rt_set_variable_free(void (*p)(void *)) { rt_variable_free_func = p ? p : free; }
void rt_set_malloc(void *(*p)(size_t)) { rt_malloc_func = p ? p : malloc; }
void rt_set_free(void (*p)(void *)) { rt_free_func = p ? p : free; }

rt_return_value_t rt_add_callback(rt_context_pointer context, nn_function_type_t type,
    rt_return_value_t (*allocate_local_context)(nn_network_t *, void *)) {
  rt_context_t *c = context;
  rt_function_callback_t *a;
  if (!c || !allocate_local_context || c->network || c->num_of_callbacks == INT_MAX)
    return RT_RET_ERROR_ALLOCATE_CALLBACK_BUFFER;
  a = lmx_nnr_array((size_t)c->num_of_callbacks + 1, sizeof(*a));
  if (!a) return RT_RET_ERROR_ALLOCATE_CALLBACK_BUFFER;
  if (c->num_of_callbacks) memcpy(a, c->callbacks, (size_t)c->num_of_callbacks * sizeof(*a));
  rt_free_func(c->callbacks);
  a[c->num_of_callbacks].type = type;
  a[c->num_of_callbacks].allocate_local_context = allocate_local_context;
  c->callbacks = a;
  ++c->num_of_callbacks;
  return RT_RET_NOERROR;
}

rt_return_value_t rt_initialize_context(rt_context_pointer context, nn_network_t *n) {
  rt_context_t *c = context;
  int i, j;
  int *list;
  if (!c || !n) return RT_RET_ERROR_INIT_VARIABLE;
  if (c->network) return RT_RET_ERROR_INITIALIZE_CONTEXT_TWICE;
  if (n->version < NN_BINARY_FORMAT_MINIMUM_VERSION || n->version > NN_BINARY_FORMAT_VERSION ||
      n->api_level > NN_API_LEVEL)
    return RT_RET_ERROR_VERSION_UNMATCH;
  if (n->buffers.size > INT_MAX || n->variables.size > INT_MAX || n->functions.size > INT_MAX ||
      n->inputs.size > INT_MAX || n->outputs.size > INT_MAX)
    return RT_RET_ERROR_INIT_VARIABLE;
  /* Raw API still requires a valid, aligned NNB memory image. Use the checked
   * lmx_nnabla_initialize_nnb entry for a sized serialized byte buffer. */
  c->network = n;
  c->num_of_buffers = (int)n->buffers.size;
  c->buffers = lmx_nnr_array(n->buffers.size, sizeof(*c->buffers));
  if (n->buffers.size && !c->buffers) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  for (i=0; i<c->num_of_buffers; ++i) c->buffers[i].allocate_type = RT_BUFFER_ALLOCATE_TYPE_INITIAL;

  c->num_of_inputs = (int)n->inputs.size;
  c->input_variable_ids = lmx_nnr_array(n->inputs.size, sizeof(*c->input_variable_ids));
  if (n->inputs.size && !c->input_variable_ids) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  list = (int *)NN_GET(n, n->inputs.list);
  for (i=0; i<c->num_of_inputs; ++i) {
    if (list[i] < 0 || (uint32_t)list[i] >= n->variables.size) return RT_RET_ERROR_INIT_VARIABLE;
    c->input_variable_ids[i] = list[i];
  }
  c->num_of_outputs = (int)n->outputs.size;
  c->output_variable_ids = lmx_nnr_array(n->outputs.size, sizeof(*c->output_variable_ids));
  if (n->outputs.size && !c->output_variable_ids) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  list = (int *)NN_GET(n, n->outputs.list);
  for (i=0; i<c->num_of_outputs; ++i) {
    if (list[i] < 0 || (uint32_t)list[i] >= n->variables.size) return RT_RET_ERROR_INIT_VARIABLE;
    c->output_variable_ids[i] = list[i];
  }
  list = (int *)NN_GET(n, n->buffers.list);
  for (i=0; i<c->num_of_buffers; ++i) {
    size_t bytes;
    if (list[i] <= 0) return RT_RET_ERROR_INIT_VARIABLE;
    bytes = (size_t)list[i];
    if (n->version == 2) {
      if (bytes > SIZE_MAX / sizeof(float)) return RT_RET_ERROR_INIT_VARIABLE;
      bytes *= sizeof(float);
    }
    c->buffers[i].buffer = rt_variable_malloc_func(bytes);
    if (!c->buffers[i].buffer) return RT_RET_ERROR_ALLOCATE_CONTEXT;
    c->buffers[i].allocate_type = RT_BUFFER_ALLOCATE_TYPE_MALLOC;
    memset(c->buffers[i].buffer, 0, bytes);
  }
  c->num_of_variables = (int)n->variables.size;
  c->variables = lmx_nnr_array(n->variables.size, sizeof(*c->variables));
  if (n->variables.size && !c->variables) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  list = (int *)NN_GET(n, n->variables.list);
  for (i=0; i<c->num_of_variables; ++i) {
    nn_variable_t *v = (nn_variable_t *)NN_GET(n, list[i]);
    c->variables[i].shape = create_rt_list_from_nn_list(n, v->shape);
    c->variables[i].type = v->type;
    c->variables[i].fp_pos = v->fp_pos;
    c->variables[i].coefficient = (v->type == NN_DATA_TYPE_INT8 || v->type == NN_DATA_TYPE_INT16)
      ? (1.0f / (float)(1u << v->fp_pos)) : 0.0f;
    if (v->data_index < 0) {
      int64_t index = -(int64_t)v->data_index - 1;
      if (index >= c->num_of_buffers) return RT_RET_ERROR_INVALID_BUFFER_INDEX;
      c->variables[i].data = c->buffers[index].buffer;
    } else c->variables[i].data = NN_GET(n, v->data_index);
  }
  c->num_of_functions = (int)n->functions.size;
  c->functions = lmx_nnr_array(n->functions.size, sizeof(*c->functions));
  if (n->functions.size && !c->functions) return RT_RET_ERROR_ALLOCATE_CONTEXT;
  list = (int *)NN_GET(n, n->functions.list);
  for (i=0; i<c->num_of_functions; ++i) {
    nn_function_t *f = (nn_function_t *)NN_GET(n, list[i]);
    int selected = 0;
    rt_function_error_t result;
    c->functions[i] = allocate_function_io(n, c, f);
    if ((f->inputs.size && !c->functions[i].func.inputs) ||
        (f->outputs.size && !c->functions[i].func.outputs)) return RT_RET_ERROR_ALLOCATE_CONTEXT;
    for (j=0; j<c->functions[i].func.num_of_inputs; ++j)
      if (!c->functions[i].func.inputs[j]) return RT_RET_ERROR_INIT_VARIABLE;
    for (j=0; j<c->functions[i].func.num_of_outputs; ++j)
      if (!c->functions[i].func.outputs[j]) return RT_RET_ERROR_INIT_VARIABLE;
    if (f->impl <= NN_END_OF_USER_DEFINED_FUNCTION_IMPLEMENT) {
      for (j=0; j<c->num_of_callbacks; ++j) if (c->callbacks[j].type == f->type) {
        rt_return_value_t r = c->callbacks[j].allocate_local_context(n, &c->functions[i]);
        if (r == RT_RET_FUNCTION_MATCH) { selected = 1; break; }
        if (r < 0) return r;
      }
    }
    if (!selected) {
      result = allocate_function_context(n, f, &c->functions[i]);
      if (result != RT_FUNCTION_ERROR_NOERROR) return (rt_return_value_t)result;
    }
    if (!c->functions[i].func.exec_func) return RT_RET_ERROR_UNKNOWN_FUNCTION;
    c->functions[i].local_initialized = 1;
  }
  c->ready = 1;
  return RT_RET_NOERROR;
}

rt_return_value_t rt_free_context(rt_context_pointer *context) {
  rt_context_t *c;
  int i;
  if (!context || !*context) return RT_RET_NOERROR;
  c = *context;
  if (c->functions) for (i=0; i<c->num_of_functions; ++i) {
    rt_function_t *f = &c->functions[i].func;
    if (c->functions[i].local_initialized && f->free_local_context_func)
      f->free_local_context_func(f);
    if (f->local_context) rt_free_func(f->local_context);
    rt_free_func(f->inputs);
    rt_free_func(f->outputs);
  }
  rt_free_func(c->functions);
  rt_free_func(c->variables);
  if (c->buffers) for (i=0; i<c->num_of_buffers; ++i)
    if (c->buffers[i].allocate_type == RT_BUFFER_ALLOCATE_TYPE_MALLOC)
      rt_variable_free_func(c->buffers[i].buffer);
  rt_free_func(c->buffers);
  rt_free_func(c->input_variable_ids);
  rt_free_func(c->output_variable_ids);
  rt_free_func(c->callbacks);
  rt_free_func(c);
  *context = NULL;
  return RT_RET_NOERROR;
}

static rt_variable_t *lmx_nnr_io(rt_context_pointer context, size_t index, int output) {
  rt_context_t *c=context;
  int count;
  int *ids;
  if (!c || !c->ready) return NULL;
  count=output ? c->num_of_outputs : c->num_of_inputs;
  ids=output ? c->output_variable_ids : c->input_variable_ids;
  if (index >= (size_t)count) return NULL;
  return &c->variables[ids[index]];
}
static int lmx_nnr_size(rt_variable_t *v) {
  int size=1, i;
  if (!v) return RT_RET_ERROR_INVALID_BUFFER_INDEX;
  for (i=0; i<v->shape.size; ++i) {
    if (v->shape.data[i] <= 0 || size > INT_MAX/v->shape.data[i]) return RT_RET_ERROR_INIT_VARIABLE;
    size *= v->shape.data[i];
  }
  return size;
}
int rt_num_of_input(rt_context_pointer p) { rt_context_t *c=p; return c && c->ready ? c->num_of_inputs : 0; }
int rt_num_of_output(rt_context_pointer p) { rt_context_t *c=p; return c && c->ready ? c->num_of_outputs : 0; }
int rt_input_size(rt_context_pointer p,size_t i) { return lmx_nnr_size(lmx_nnr_io(p,i,0)); }
int rt_output_size(rt_context_pointer p,size_t i) { return lmx_nnr_size(lmx_nnr_io(p,i,1)); }
int rt_input_dimension(rt_context_pointer p,size_t i) { rt_variable_t *v=lmx_nnr_io(p,i,0); return v?v->shape.size:RT_RET_ERROR_INVALID_BUFFER_INDEX; }
int rt_output_dimension(rt_context_pointer p,size_t i) { rt_variable_t *v=lmx_nnr_io(p,i,1); return v?v->shape.size:RT_RET_ERROR_INVALID_BUFFER_INDEX; }
int rt_input_shape(rt_context_pointer p,size_t i,size_t j) { rt_variable_t *v=lmx_nnr_io(p,i,0); return v && j<(size_t)v->shape.size?v->shape.data[j]:RT_RET_ERROR_INVALID_BUFFER_INDEX; }
int rt_output_shape(rt_context_pointer p,size_t i,size_t j) { rt_variable_t *v=lmx_nnr_io(p,i,1); return v && j<(size_t)v->shape.size?v->shape.data[j]:RT_RET_ERROR_INVALID_BUFFER_INDEX; }
void *rt_input_buffer(rt_context_pointer p,size_t i) { rt_variable_t *v=lmx_nnr_io(p,i,0); return v?v->data:NULL; }
void *rt_output_buffer(rt_context_pointer p,size_t i) { rt_variable_t *v=lmx_nnr_io(p,i,1); return v?v->data:NULL; }
static nn_variable_t *lmx_nnr_variable(rt_context_pointer p,size_t i,int output) {
  rt_context_t *c=p;
  int *list;
  if (!lmx_nnr_io(p,i,output)) return NULL;
  list=(int *)NN_GET(c->network,c->network->variables.list);
  return (nn_variable_t *)NN_GET(c->network,list[output?c->output_variable_ids[i]:c->input_variable_ids[i]]);
}
nn_variable_t *rt_input_variable(rt_context_pointer p,size_t i) { return lmx_nnr_variable(p,i,0); }
nn_variable_t *rt_output_variable(rt_context_pointer p,size_t i) { return lmx_nnr_variable(p,i,1); }
rt_return_value_t rt_forward(rt_context_pointer p) {
  rt_context_t *c=p;
  int i;
  if (!c || !c->ready) return RT_RET_ERROR_INIT_VARIABLE;
  for (i=0; i<c->num_of_functions; ++i) {
    rt_function_error_t r=c->functions[i].func.exec_func(&c->functions[i].func);
    if (r != RT_FUNCTION_ERROR_NOERROR) return (rt_return_value_t)r;
  }
  return RT_RET_NOERROR;
}
const char *const rt_nnabla_version(void) { return NN_NNABLA_VERSION; }
const char *const rt_c_runtime_version(void) { return NN_C_RUNTIME_VERSION; }
const int rt_nnb_version(void) { return NN_BINARY_FORMAT_VERSION; }
#if NN_API_LEVEL != 44
#error Update the pinned NNabla revision string with the new upstream header.
#endif
const char *const rt_nnb_revision(void) { return "API_LEVEL_44"; }
