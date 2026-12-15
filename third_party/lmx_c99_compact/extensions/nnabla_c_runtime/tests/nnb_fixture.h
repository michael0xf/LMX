#ifndef LMX_NNABLA_TEST_FIXTURE_H
#define LMX_NNABLA_TEST_FIXTURE_H
#include <nnablart/runtime.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>
/* Tiny real NNB v3 image, created without a model exporter or Python. */
typedef struct {
  nn_network_t net;
  int32_t index[9];
  unsigned char data[256];
} lmx_nnr_fixture;
static void *lmx_nnr_fixture_entry(lmx_nnr_fixture *f, int id) {
 return f->data+f->index[id];
}
static size_t lmx_nnr_make_fixture(lmx_nnr_fixture *f) {
 int32_t buffers[]={16,16},variables[]={5,6},functions[]={7};
 int32_t input=0,output=1,shape=4;
 nn_variable_t v;
 nn_function_relu_t relu;
 size_t offset=0;
 memset(f,0,sizeof(*f));
 f->net.version=3;f->net.api_level=NN_API_LEVEL;
 f->net.buffers=(nn_list_t){2,0};f->net.variables=(nn_list_t){2,1};
 f->net.functions=(nn_list_t){1,2};f->net.inputs=(nn_list_t){1,3};
 f->net.outputs=(nn_list_t){1,4};f->net.memory.num_of_data=9;
#define LMX_NNR_PUT(id,p,n) do { f->index[id]=(int32_t)offset; memcpy(f->data+offset,p,n); offset=((offset+(n)+3)/4)*4; } while(0)
 LMX_NNR_PUT(0,buffers,sizeof(buffers));LMX_NNR_PUT(1,variables,sizeof(variables));
 LMX_NNR_PUT(2,functions,sizeof(functions));LMX_NNR_PUT(3,&input,sizeof(input));
 LMX_NNR_PUT(4,&output,sizeof(output));
 memset(&v,0,sizeof(v));v.id=0;v.shape=(nn_list_t){1,8};v.type=NN_DATA_TYPE_FLOAT;v.data_index=-1;
 LMX_NNR_PUT(5,&v,sizeof(v));v.id=1;v.data_index=-2;LMX_NNR_PUT(6,&v,sizeof(v));
 memset(&relu,0,sizeof(relu));relu.type=NN_FUNCTION_RELU;relu.impl=NN_FUNCTION_IMPLEMENT_FLOAT;
 relu.inputs=f->net.inputs;relu.outputs=f->net.outputs;
 LMX_NNR_PUT(7,&relu,sizeof(relu));LMX_NNR_PUT(8,&shape,sizeof(shape));
#undef LMX_NNR_PUT
 f->net.memory.data_size=(nn_size_t)offset;
 return sizeof(nn_network_t)+sizeof(f->index)+offset;
}
#endif
