#include <lmx_nnabla_nnb.h>
#include <stdio.h>
#include <stdlib.h>
#include "nnb_fixture.h"
#define CHECK(c) do { if(!(c)){fprintf(stderr,"line %d: %s\n",__LINE__,#c);return 1;} } while(0)
static size_t calls,fail_at,outstanding;
static void *tracked_malloc(size_t n) {
 void *p;
 ++calls;if(fail_at && calls==fail_at)return NULL;
 p=malloc(n);if(p)++outstanding;return p;
}
static void tracked_free(void *p) {if(p){--outstanding;free(p);}}
int main(void) {
 lmx_nnr_fixture f;
 size_t bytes=lmx_nnr_make_fixture(&f),i,all_calls;
 rt_context_pointer c=NULL;
 unsigned char unaligned[sizeof(f)+4];
 CHECK(lmx_nnabla_validate_nnb(NULL,bytes)<0);
 for(i=0;i<bytes;++i) CHECK(lmx_nnabla_validate_nnb(&f,i)<0);
 memcpy(unaligned+1,&f,bytes);
 CHECK(lmx_nnabla_validate_nnb(unaligned+1,bytes)==LMX_NNABLA_NNB_ALIGNMENT);
 f.index[5]=-1;CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 f.index[5]=INT32_MAX;CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 ((int32_t *)lmx_nnr_fixture_entry(&f,3))[0]=2;CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 ((int32_t *)lmx_nnr_fixture_entry(&f,0))[0]=1;CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 ((int32_t *)lmx_nnr_fixture_entry(&f,8))[0]=-1;CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 ((nn_variable_t *)lmx_nnr_fixture_entry(&f,5))->data_index=INT32_MIN;
 CHECK(lmx_nnabla_validate_nnb(&f,bytes)<0);lmx_nnr_make_fixture(&f);
 ((nn_function_t *)lmx_nnr_fixture_entry(&f,7))->type=NN_FUNCTION_RNN;
 CHECK(lmx_nnabla_validate_nnb(&f,bytes)==LMX_NNABLA_NNB_UNSUPPORTED_FUNCTION);lmx_nnr_make_fixture(&f);
 /* Packed SIGN uses complete uint32_t words, including partial last words. */
 for(i=33;i<=65;i+=32) {
  uint32_t j,words=(uint32_t)((i+31)/32);
  ((int32_t *)lmx_nnr_fixture_entry(&f,8))[0]=(int32_t)i;
  ((int32_t *)lmx_nnr_fixture_entry(&f,0))[0]=(int32_t)(words*4);
  ((int32_t *)lmx_nnr_fixture_entry(&f,0))[1]=(int32_t)(words*4);
  ((nn_variable_t *)lmx_nnr_fixture_entry(&f,5))->type=NN_DATA_TYPE_SIGN;
  ((nn_variable_t *)lmx_nnr_fixture_entry(&f,6))->type=NN_DATA_TYPE_SIGN;
  CHECK(lmx_nnabla_validate_nnb(&f,bytes)==0);
  CHECK(rt_allocate_context(&c)==0);
  CHECK(lmx_nnabla_initialize_nnb(c,&f,bytes)==0);
  CHECK(rt_forward(c)==0);
  for(j=0;j<words-1;++j) CHECK(((uint32_t *)rt_output_buffer(c,0))[j]==UINT32_MAX);
  CHECK(((uint32_t *)rt_output_buffer(c,0))[words-1]==1);
  CHECK(rt_free_context(&c)==0);
  lmx_nnr_make_fixture(&f);
 }
 rt_set_malloc(tracked_malloc);rt_set_free(tracked_free);
 rt_set_variable_malloc(tracked_malloc);rt_set_variable_free(tracked_free);
 calls=0;CHECK(rt_allocate_context(&c)==0);CHECK(lmx_nnabla_initialize_nnb(c,&f,bytes)==0);all_calls=calls;
 CHECK(rt_free_context(&c)==0 && outstanding==0);
 for(i=1;i<=all_calls;++i) {
  int status;
  calls=0;fail_at=i;status=rt_allocate_context(&c);
  if(!status) status=lmx_nnabla_initialize_nnb(c,&f,bytes);
  CHECK(status<0);
  CHECK(rt_free_context(&c)==0 && c==NULL && outstanding==0);
 }
 fail_at=0;
 CHECK(rt_allocate_context(&c)==0);
 ((nn_function_t *)lmx_nnr_fixture_entry(&f,7))->type=NN_FUNCTION_ACOS;
 CHECK(rt_initialize_context(c,&f.net)<0);CHECK(rt_forward(c)<0);
 CHECK(rt_free_context(&c)==0 && outstanding==0);
 rt_set_malloc(NULL);rt_set_free(NULL);rt_set_variable_malloc(NULL);rt_set_variable_free(NULL);
 printf("NNB bounds, unsupported function and %lu allocation-failure positions PASS\n",(unsigned long)all_calls);
 return 0;
}
