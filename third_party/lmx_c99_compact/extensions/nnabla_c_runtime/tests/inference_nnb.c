#include <lmx_nnabla_nnb.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "nnb_fixture.h"
#define CHECK(c) do { if(!(c)){fprintf(stderr,"line %d: %s\n",__LINE__,#c);return 1;} } while(0)
int main(void) {
 lmx_nnr_fixture image;
 size_t size=lmx_nnr_make_fixture(&image);
 rt_context_pointer context=NULL;
 float input[]={-3.0f,0.0f,1.25f,7.0f};
 float expected[]={0.0f,0.0f,1.25f,7.0f};
 int i;
 CHECK(strcmp(rt_nnb_revision(),"API_LEVEL_44")==0);
 CHECK(strcmp(rt_nnabla_version(),"1.34.0.dev1")==0);
 CHECK(strcmp(rt_c_runtime_version(),"1.2.0.dev1_c1")==0);
 CHECK(rt_nnb_version()==3);
 CHECK(lmx_nnabla_validate_nnb(&image,size)==0);
 CHECK(rt_allocate_context(&context)==RT_RET_NOERROR);
 CHECK(lmx_nnabla_initialize_nnb(context,&image,size)==0);
 CHECK(rt_num_of_input(context)==1 && rt_num_of_output(context)==1);
 CHECK(rt_input_size(context,0)==4 && rt_output_size(context,0)==4);
 CHECK(rt_input_dimension(context,0)==1 && rt_output_shape(context,0,0)==4);
 CHECK(rt_input_variable(context,0)->type==NN_DATA_TYPE_FLOAT);
 CHECK(rt_input_buffer(context,1)==NULL && rt_output_buffer(context,1)==NULL);
 CHECK(rt_input_shape(context,0,1)==RT_RET_ERROR_INVALID_BUFFER_INDEX);
 CHECK(rt_input_size(context,1)==RT_RET_ERROR_INVALID_BUFFER_INDEX);
 CHECK(rt_initialize_context(context,&image.net)==RT_RET_ERROR_INITIALIZE_CONTEXT_TWICE);
 for(i=0;i<100;++i) {
  memcpy(rt_input_buffer(context,0),input,sizeof(input));
  CHECK(rt_forward(context)==RT_RET_NOERROR);
  CHECK(memcmp(rt_output_buffer(context,0),expected,sizeof(expected))==0);
 }
 CHECK(rt_free_context(&context)==RT_RET_NOERROR && context==NULL);
 CHECK(rt_free_context(&context)==RT_RET_NOERROR);
 /* Same serialized image reloads into a fresh context with clean buffers. */
 CHECK(rt_allocate_context(&context)==0);
 CHECK(lmx_nnabla_initialize_nnb(context,&image,size)==0);
 CHECK(rt_forward(context)==0);
 for(i=0;i<4;++i) CHECK(((float *)rt_output_buffer(context,0))[i]==0);
 CHECK(rt_free_context(&context)==0);
 printf("NNB ReLU: 100 repeated forwards, reload, accessors and lifetime PASS\n");
 return 0;
}
