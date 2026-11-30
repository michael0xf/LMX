/* Checked NNB container entry. This validates representation, not arbitrary
 * operator mathematics. See lmx_nnabla_nnb.h for the complete contract. */
#include <lmx_nnabla_nnb.h>
#include <float.h>
#include <limits.h>
#include <stdint.h>
#include <string.h>

typedef struct {
  const nn_network_t *net;
  const unsigned char *index;
  const unsigned char *data;
  size_t bytes;
} lmx_nnr_view;

static int supported_abi(void) {
  nn_variable_t v;
  nn_function_t f;
  uint32_t bits;
  const uint32_t endian=1;
  if (sizeof(int)!=4 || sizeof(float)!=4 || FLT_RADIX!=2 || FLT_MANT_DIG!=24 ||
      sizeof(nn_network_t)!=56 || sizeof(nn_list_t)!=8 || sizeof(nn_variable_t)!=20 ||
      sizeof(nn_function_t)!=20 || *(const unsigned char *)&endian!=1)
    return 0;
  memset(&v,0,sizeof(v)); v.type=NN_DATA_TYPE_INT8; v.fp_pos=5;
  memcpy(&bits,(const unsigned char *)&v+12,4);
  if (bits!=UINT32_C(0x52)) return 0;
  memset(&f,0,sizeof(f)); f.type=NN_FUNCTION_RELU; f.impl=1;
  memcpy(&bits,&f,4);
  return bits==UINT32_C(0x0001000e);
}
static const void *entry(const lmx_nnr_view *v, int32_t id, size_t bytes, size_t align) {
  int32_t off;
  if (id<0 || (uint32_t)id>=v->net->memory.num_of_data) return NULL;
  memcpy(&off,v->index+(size_t)id*sizeof(off),sizeof(off));
  if (off<0 || (size_t)off>v->bytes || bytes>v->bytes-(size_t)off ||
      ((uintptr_t)(v->data+(size_t)off)%align)!=0) return NULL;
  return v->data+(size_t)off;
}
static int list_data(const lmx_nnr_view *v, nn_list_t list, const int32_t **out) {
  const int32_t *p;
  if (list.size>INT_MAX || (size_t)list.size>SIZE_MAX/sizeof(*p)) return 0;
  p=entry(v,list.list,(size_t)list.size*sizeof(*p),4);
  if (!p) return 0;
  if (out) *out=p;
  return 1;
}
static int record_fits(const lmx_nnr_view *v, const void *p, size_t bytes) {
  size_t offset=(size_t)((const unsigned char *)p-v->data);
  return offset<=v->bytes && bytes<=v->bytes-offset;
}
static int variable_ids(const lmx_nnr_view *v, nn_list_t list) {
  const int32_t *ids;
  uint32_t i;
  if (!list_data(v,list,&ids)) return 0;
  for (i=0;i<list.size;++i) if (ids[i]<0 || (uint32_t)ids[i]>=v->net->variables.size) return 0;
  return 1;
}
static int function_record(const lmx_nnr_view *v, const nn_function_t *f) {
  switch(f->type) {
#include "nnb_function_records.inc"
  default: return LMX_NNABLA_NNB_UNSUPPORTED_FUNCTION;
  }
}
int lmx_nnabla_validate_nnb(const void *data, size_t size) {
  lmx_nnr_view v;
  const nn_network_t *n;
  const int32_t *buffers,*variables,*functions,*shape;
  size_t index_bytes,data_start;
  uint32_t i,j;
  if (!data || size<sizeof(nn_network_t)) return LMX_NNABLA_NNB_INVALID;
  if (((uintptr_t)data%4)!=0) return LMX_NNABLA_NNB_ALIGNMENT;
  if (!supported_abi()) return LMX_NNABLA_NNB_ABI;
  n=data;
  if (n->version<NN_BINARY_FORMAT_MINIMUM_VERSION || n->version>NN_BINARY_FORMAT_VERSION ||
      n->api_level>NN_API_LEVEL || !n->memory.num_of_data || n->memory.num_of_data>INT_MAX ||
      (size_t)n->memory.num_of_data>(size-sizeof(*n))/sizeof(int32_t))
    return LMX_NNABLA_NNB_INVALID;
  index_bytes=(size_t)n->memory.num_of_data*sizeof(int32_t);
  data_start=sizeof(*n)+index_bytes;
  if (n->memory.data_size>size-data_start) return LMX_NNABLA_NNB_INVALID;
  v.net=n;v.index=(const unsigned char *)data+sizeof(*n);
  v.data=(const unsigned char *)data+data_start;v.bytes=n->memory.data_size;
  if (!list_data(&v,n->buffers,&buffers) || !list_data(&v,n->variables,&variables) ||
      !list_data(&v,n->functions,&functions) || !variable_ids(&v,n->inputs) ||
      !variable_ids(&v,n->outputs)) return LMX_NNABLA_NNB_INVALID;
  for (i=0;i<n->buffers.size;++i) if (buffers[i]<=0) return LMX_NNABLA_NNB_INVALID;
  for (i=0;i<n->variables.size;++i) {
    const nn_variable_t *var=entry(&v,variables[i],sizeof(*var),4);
    size_t count=1,bytes,align;
    if (!var || !list_data(&v,var->shape,&shape) || var->type>=END_OF_NN_DATA_TYPE)
      return LMX_NNABLA_NNB_INVALID;
    for (j=0;j<var->shape.size;++j) {
      if (shape[j]<=0 || count>(size_t)INT_MAX/(size_t)shape[j]) return LMX_NNABLA_NNB_INVALID;
      count*=(size_t)shape[j];
    }
    switch (var->type) {
    case NN_DATA_TYPE_FLOAT: if (count>SIZE_MAX/4) return LMX_NNABLA_NNB_INVALID; align=4;bytes=count*4;break;
    case NN_DATA_TYPE_INT16: if (count>SIZE_MAX/2) return LMX_NNABLA_NNB_INVALID; align=2;bytes=count*2;break;
    case NN_DATA_TYPE_INT8: align=1;bytes=count;break;
    case NN_DATA_TYPE_SIGN: align=4;bytes=((count+31)/32)*4;break;
    default: return LMX_NNABLA_NNB_INVALID;
    }
    if (var->data_index<0) {
      int64_t b=-(int64_t)var->data_index-1;
      size_t capacity;
      if (b>=n->buffers.size) return LMX_NNABLA_NNB_INVALID;
      capacity=(size_t)buffers[b];
      if (n->version==2) {
        if (capacity>SIZE_MAX/4) return LMX_NNABLA_NNB_INVALID;
        capacity*=4;
      }
      if (bytes>capacity) return LMX_NNABLA_NNB_INVALID;
    } else if (!entry(&v,var->data_index,bytes,align)) return LMX_NNABLA_NNB_INVALID;
  }
  for (i=0;i<n->functions.size;++i) {
    const nn_function_t *f=entry(&v,functions[i],sizeof(*f),4);
    int result;
    if (!f || !variable_ids(&v,f->inputs) || !variable_ids(&v,f->outputs))
      return LMX_NNABLA_NNB_INVALID;
    result=function_record(&v,f);
    if (result) return result;
  }
  return LMX_NNABLA_NNB_OK;
}
int lmx_nnabla_initialize_nnb(rt_context_pointer context, void *data, size_t size) {
  int r=lmx_nnabla_validate_nnb(data,size);
  return r ? r : (int)rt_initialize_context(context,data);
}
