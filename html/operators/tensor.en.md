# Tensors

[All operator groups](../operators.en.md)

Group: `tensor`.

## Libraries

- [mint](#library-tensors-mint)
- [utensil](#library-tensors-utensil)

<a id="library-tensors-mint"></a>
## mint

A compact tensor and inference implementation whose shape metadata describes the number of scalar elements.

[Library help](../../docs/core_catalog/bindings/tensors_mint.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/tensors_mint.lm3) · [Operation catalog](../../docs/core_catalog/catalog/tensors_mint.lmx)

### Example

Count the elements of a CPU tensor with shape [2,3,4].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_tensors_mint\capi_8ec8ab463f0558b0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_t` | A live CPU mt\_tensor with ndim=3, shape=\[2,3,4\] and valid fixture-owned tensor storage. |

Conditions of this example:

- Build the actual CPU implementation once with MT\_IMPLEMENTATION; a declaration-only include is insufficient.
- Use nonnegative dimensions whose product fits int; this fixture does not invoke GPU stubs.
- The fixture owns the tensor and frees it using mint's matching allocator API after the count.

The example check expects: `24`.

[Example, result check and source references](../../docs/core_catalog/bindings/tensors_mint.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`tensor\mt_adaptive_avg_pool_2d`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L219) | `static inline mt_tensor * mt_adaptive_avg_pool_2d ( mt_tensor * x , int out_h , int out_w )` |
| [`tensor\mt_add`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L221) | `static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )` |
| [`tensor\mt_affine`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L225) | `static inline mt_tensor * mt_affine ( mt_tensor * x , mt_tensor * w , mt_tensor * b )` |
| [`tensor\mt_avg_pool_2d`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L227) | `static inline mt_tensor * mt_avg_pool_2d ( mt_tensor * x , int kernel_size , int stride , int * pad )` |
| [`tensor\mt_concat`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L230) | `static inline mt_tensor * mt_concat ( mt_tensor * * inputs , int num_inputs , int axis )` |
| [`tensor\mt_convolve_2d`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L232) | `static inline mt_tensor * mt_convolve_2d ( mt_tensor * x , mt_tensor * w , mt_tensor * b , int stride , int * pads , int * dilations , int group )` |
| [`tensor\mt_div`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L236) | `static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )` |
| [`tensor\mt_exp`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L238) | `static inline mt_tensor * mt_exp ( mt_tensor * a )` |
| [`tensor\mt_global_avg_pool_2d`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L241) | `static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )` |
| [`tensor\mt_image_resize`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L243) | `static inline mt_tensor * mt_image_resize ( mt_tensor * t , int target_height , int target_width )` |
| [`tensor\mt_image_standardize`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L246) | `static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )` |
| [`tensor\mt_instance_normalize`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L248) | `static inline mt_tensor * mt_instance_normalize ( mt_tensor * t , mt_tensor * scale , mt_tensor * b , float epsilon )` |
| [`tensor\mt_layer_debug_info`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L392) | `static inline void mt_layer_debug_info ( mt_layer * l )` |
| [`tensor\mt_layer_kind_to_string`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L391) | `static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )` |
| [`tensor\mt_leaky_relu_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L251) | `static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )` |
| [`tensor\mt_local_response_norm`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L253) | `static inline mt_tensor * mt_local_response_norm ( mt_tensor * t , int size , float alpha , float beta , float k )` |
| [`tensor\mt_matmul`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L256) | `static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )` |
| [`tensor\mt_max`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L261) | `static inline mt_tensor * mt_max ( mt_tensor * input , int axis , int keep_dims )` |
| [`tensor\mt_maxpool_2d`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L258) | `static inline mt_tensor * mt_maxpool_2d ( mt_tensor * x , int kernel_size , int stride , int * pads )` |
| [`tensor\mt_mean`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L263) | `static inline mt_tensor * mt_mean ( mt_tensor * input , int axis , int keep_dims )` |
| [`tensor\mt_min`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L265) | `static inline mt_tensor * mt_min ( mt_tensor * input , int axis , int keep_dims )` |
| [`tensor\mt_model_free`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L382) | `static inline void mt_model_free ( mt_model * model )` |
| [`tensor\mt_model_get_output`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L383) | `static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )` |
| [`tensor\mt_model_load`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L381) | `static inline mt_model * mt_model_load ( const char * filename )` |
| [`tensor\mt_model_run`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L384) | `static inline void mt_model_run ( mt_model * model , void ( * callbak ) ( int layer_index , int layer_count , void * data ) , void * data )` |
| [`tensor\mt_model_set_input`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L388) | `static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )` |
| [`tensor\mt_mul`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L267) | `static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )` |
| [`tensor\mt_reduce`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L269) | `static inline mt_tensor * mt_reduce ( mt_tensor * t , int axis , mt_reduce_func reduce_op , float init_val , int keep_dims )` |
| [`tensor\mt_relu_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L272) | `static inline void mt_relu_inplace ( mt_tensor * t )` |
| [`tensor\mt_sigmoid_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L274) | `static inline void mt_sigmoid_inplace ( mt_tensor * t )` |
| [`tensor\mt_softmax`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L276) | `static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )` |
| [`tensor\mt_sub`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L278) | `static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )` |
| [`tensor\mt_sum`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L280) | `static inline mt_tensor * mt_sum ( mt_tensor * input , int axis , int keep_dims )` |
| [`tensor\mt_tensor_alloc`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L290) | `static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )` |
| [`tensor\mt_tensor_alloc_fill`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L292) | `static inline mt_tensor * mt_tensor_alloc_fill ( int * shape , int ndim , float value )` |
| [`tensor\mt_tensor_alloc_random`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L296) | `static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )` |
| [`tensor\mt_tensor_alloc_values`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L294) | `static inline mt_tensor * mt_tensor_alloc_values ( int * shape , int ndim , float * values )` |
| [`tensor\mt_tensor_clone`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L299) | `static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )` |
| [`tensor\mt_tensor_count_element`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L301) | `static inline int mt_tensor_count_element ( mt_tensor * t )` |
| [`tensor\mt_tensor_debug_info`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L303) | `static inline void mt_tensor_debug_info ( mt_tensor * t )` |
| [`tensor\mt_tensor_free`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L305) | `static inline void mt_tensor_free ( mt_tensor * t )` |
| [`tensor\mt_tensor_load_image`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L308) | `mt_tensor * mt_tensor_load_image ( char * filename )` |
| [`tensor\mt_tensor_pad`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L310) | `static inline mt_tensor * mt_tensor_pad ( mt_tensor * t , int * pads , mt_pad_mode mode )` |
| [`tensor\mt_tensor_permute_dims`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L312) | `static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )` |
| [`tensor\mt_tensor_print`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L314) | `static inline void mt_tensor_print ( mt_tensor * t )` |
| [`tensor\mt_tensor_reshape_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L316) | `static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )` |
| [`tensor\mt_tensor_slice`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L319) | `static inline mt_tensor * mt_tensor_slice ( mt_tensor * t , int * starts , int * ends , int * axes , int * steps , int num_axes )` |
| [`tensor\mt_tensor_split`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L322) | `static inline void mt_tensor_split ( mt_tensor * t , int axis , int * splits , int n_split , mt_tensor * * out )` |
| [`tensor\mt_tensor_squeeze_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L327) | `static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )` |
| [`tensor\mt_tensor_unsqueeze_inplace`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L325) | `static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )` |
| [`tensor\mt_upsample`](../../third_party/lmx_c99_compact/vendor/mint/mint.h#L283) | `static inline mt_tensor * mt_upsample ( mt_tensor * input , float x_scale , float y_scale , int mode )` |

<a id="library-tensors-utensil"></a>
## utensil

Tensor operations and neural-network utilities include a CPU mean-squared-error reduction with an optional gradient destination.

[Library help](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/tensors_utensil.lm3) · [Operation catalog](../../docs/core_catalog/catalog/tensors_utensil.lmx)

### Example

Compare prediction [1,3] with target [1,1]; the mean of squared differences is 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_tensors_utensil\capi_39f1c95ba963d9cb(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_pred` | A live two-element UT\_CPU tensor with data \[1.0,3.0\]. |
| `arg_target` | A distinct live UT\_CPU tensor of the same shape with data \[1.0,1.0\]. |
| `arg_grad_in` | An admitted null ut\_tensor pointer, selecting loss calculation without a gradient output. |

Conditions of this example:

- Compile the implementation-bearing utensil header in one translation unit and select UT\_CPU.
- Both inputs have the same nonzero element count. No Metal/GPU stub is used.
- The inputs are borrowed; the fixture releases both tensors with the library's reference-count/lifetime API after the call.

The example check expects: `2.0`.

[Example, result check and source references](../../docs/core_catalog/bindings/tensors_utensil.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`tensor\ew_add`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1155) | `static void ew_add ( float * out , const float * a , const float * b , int n )` |
| [`tensor\ew_binary`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1182) | `static ut_tensor * ew_binary ( ut_tensor * a , ut_tensor * b , const char * kern , void ( * fn ) ( float * , const float * , const float * , int ) )` |
| [`tensor\ew_div`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1164) | `static void ew_div ( float * out , const float * a , const float * b , int n )` |
| [`tensor\ew_exp`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1134) | `static void ew_exp ( float * out , const float * a , int n )` |
| [`tensor\ew_hardsigmoid`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1149) | `static void ew_hardsigmoid ( float * out , const float * a , int n )` |
| [`tensor\ew_hardswish`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1152) | `static void ew_hardswish ( float * out , const float * a , int n )` |
| [`tensor\ew_mul`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1161) | `static void ew_mul ( float * out , const float * a , const float * b , int n )` |
| [`tensor\ew_neg`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1131) | `static void ew_neg ( float * out , const float * a , int n )` |
| [`tensor\ew_relu`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1143) | `static void ew_relu ( float * out , const float * a , int n )` |
| [`tensor\ew_relu6`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1146) | `static void ew_relu6 ( float * out , const float * a , int n )` |
| [`tensor\ew_sigmoid`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1137) | `static void ew_sigmoid ( float * out , const float * a , int n )` |
| [`tensor\ew_sub`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1158) | `static void ew_sub ( float * out , const float * a , const float * b , int n )` |
| [`tensor\ew_tanh`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1140) | `static void ew_tanh ( float * out , const float * a , int n )` |
| [`tensor\ew_unary`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1167) | `static ut_tensor * ew_unary ( ut_tensor * a , const char * kern , void ( * fn ) ( float * , const float * , int ) )` |
| [`tensor\gemm`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1235) | `static void gemm ( const float * a , const float * b , float * c , int m , int n , int k , bool ta , bool tb )` |
| [`tensor\ut_adam_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2879) | `ut_adam ut_adam_alloc ( ut_tensor * * params , int n , float lr , float beta1 , float beta2 , float eps , float wd )` |
| [`tensor\ut_adam_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2924) | `void ut_adam_free ( ut_adam * o )` |
| [`tensor\ut_adam_step`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2898) | `void ut_adam_step ( ut_adam * o , float clip )` |
| [`tensor\ut_add`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1209) | `ut_tensor * ut_add ( ut_tensor * a , ut_tensor * b )` |
| [`tensor\ut_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L993) | `ut_tensor * ut_alloc ( int ndim , const int * dim , ut_dev dev )` |
| [`tensor\ut_avgpool2d`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2691) | `ut_tensor * ut_avgpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad )` |
| [`tensor\ut_avgpool2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2713) | `ut_tensor * ut_avgpool2d_backward ( ut_tensor * grad_out , int N , int C , int H , int W , int kh , int kw , int stride , int pad )` |
| [`tensor\ut_batchnorm2d_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2373) | `ut_batchnorm2d ut_batchnorm2d_alloc ( int c , ut_dev dev )` |
| [`tensor\ut_batchnorm2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2497) | `ut_tensor * ut_batchnorm2d_backward ( ut_batchnorm2d * l , ut_batchnorm2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_batchnorm2d_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2573) | `void ut_batchnorm2d_cache_free ( ut_batchnorm2d_cache * c )` |
| [`tensor\ut_batchnorm2d_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2392) | `ut_tensor * ut_batchnorm2d_forward ( ut_batchnorm2d * l , ut_tensor * x , bool training , ut_batchnorm2d_cache * cache )` |
| [`tensor\ut_batchnorm2d_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2577) | `void ut_batchnorm2d_free ( ut_batchnorm2d * l )` |
| [`tensor\ut_clone`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1027) | `ut_tensor * ut_clone ( ut_tensor * t )` |
| [`tensor\ut_col2im`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1636) | `ut_tensor * ut_col2im ( ut_tensor * col , int N , int C , int H , int W , int kh , int kw , int stride , int pad )` |
| [`tensor\ut_conv1d_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1676) | `ut_conv1d ut_conv1d_alloc ( int in_c , int out_c , int kw , int stride , int pad , bool bias , ut_dev dev )` |
| [`tensor\ut_conv1d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1723) | `ut_tensor * ut_conv1d_backward ( ut_conv1d * l , ut_conv1d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_conv1d_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1768) | `void ut_conv1d_cache_free ( ut_conv1d_cache * c )` |
| [`tensor\ut_conv1d_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1685) | `ut_tensor * ut_conv1d_forward ( ut_conv1d * l , ut_tensor * x , ut_conv1d_cache * cache )` |
| [`tensor\ut_conv1d_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1772) | `void ut_conv1d_free ( ut_conv1d * l )` |
| [`tensor\ut_conv2d_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2023) | `ut_conv2d ut_conv2d_alloc ( int in_c , int out_c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )` |
| [`tensor\ut_conv2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2110) | `ut_tensor * ut_conv2d_backward ( ut_conv2d * l , ut_conv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_conv2d_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2196) | `void ut_conv2d_cache_free ( ut_conv2d_cache * c )` |
| [`tensor\ut_conv2d_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2033) | `ut_tensor * ut_conv2d_forward ( ut_conv2d * l , ut_tensor * x , ut_conv2d_cache * cache )` |
| [`tensor\ut_conv2d_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2201) | `void ut_conv2d_free ( ut_conv2d * l )` |
| [`tensor\ut_cross_entropy`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2784) | `float ut_cross_entropy ( ut_tensor * logits , const int * labels , ut_tensor * grad_in )` |
| [`tensor\ut_div`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1212) | `ut_tensor * ut_div ( ut_tensor * a , ut_tensor * b )` |
| [`tensor\ut_dwconv2d_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2213) | `ut_dwconv2d ut_dwconv2d_alloc ( int c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )` |
| [`tensor\ut_dwconv2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2283) | `ut_tensor * ut_dwconv2d_backward ( ut_dwconv2d * l , ut_dwconv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_dwconv2d_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2361) | `void ut_dwconv2d_cache_free ( ut_dwconv2d_cache * c )` |
| [`tensor\ut_dwconv2d_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2224) | `ut_tensor * ut_dwconv2d_forward ( ut_dwconv2d * l , ut_tensor * x , ut_dwconv2d_cache * cache )` |
| [`tensor\ut_dwconv2d_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2365) | `void ut_dwconv2d_free ( ut_dwconv2d * l )` |
| [`tensor\ut_exp`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1202) | `ut_tensor * ut_exp ( ut_tensor * a )` |
| [`tensor\ut_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1035) | `void ut_free ( ut_tensor * t )` |
| [`tensor\ut_from_data`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1020) | `ut_tensor * ut_from_data ( int ndim , const int * dim , const float * data , ut_dev dev )` |
| [`tensor\ut_global_avgpool2d`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2588) | `ut_tensor * ut_global_avgpool2d ( ut_tensor * x )` |
| [`tensor\ut_global_avgpool2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2615) | `ut_tensor * ut_global_avgpool2d_backward ( ut_tensor * grad_out , int H , int W )` |
| [`tensor\ut_hardsigmoid`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1207) | `ut_tensor * ut_hardsigmoid ( ut_tensor * a )` |
| [`tensor\ut_hardswish`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1208) | `ut_tensor * ut_hardswish ( ut_tensor * a )` |
| [`tensor\ut_im2col`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1598) | `ut_tensor * ut_im2col ( ut_tensor * x , int kh , int kw , int stride , int pad )` |
| [`tensor\ut_index`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L938) | `int ut_index ( ut_shape s , const int * idx )` |
| [`tensor\ut_layernorm_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1430) | `ut_layernorm ut_layernorm_alloc ( int d , ut_dev dev )` |
| [`tensor\ut_layernorm_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1526) | `ut_tensor * ut_layernorm_backward ( ut_layernorm * l , ut_layernorm_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_layernorm_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1585) | `void ut_layernorm_cache_free ( ut_layernorm_cache * c )` |
| [`tensor\ut_layernorm_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1446) | `ut_tensor * ut_layernorm_forward ( ut_layernorm * l , ut_tensor * x , ut_layernorm_cache * cache )` |
| [`tensor\ut_layernorm_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1589) | `void ut_layernorm_free ( ut_layernorm * l )` |
| [`tensor\ut_linear_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1330) | `ut_linear ut_linear_alloc ( int in , int out , bool bias , ut_dev dev )` |
| [`tensor\ut_linear_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1362) | `ut_tensor * ut_linear_backward ( ut_linear * l , ut_tensor * x , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )` |
| [`tensor\ut_linear_forward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1339) | `ut_tensor * ut_linear_forward ( ut_linear * l , ut_tensor * x )` |
| [`tensor\ut_linear_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1385) | `void ut_linear_free ( ut_linear * l )` |
| [`tensor\ut_lstm_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1787) | `ut_lstm ut_lstm_alloc ( int in , int hidden , ut_dev dev )` |
| [`tensor\ut_lstm_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1864) | `void ut_lstm_backward ( ut_lstm * l , ut_lstm_cache * c , ut_tensor * dh , ut_tensor * dc , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db , ut_tensor * * dx , ut_tensor * * dh_prev , ut_tensor * * dc_prev )` |
| [`tensor\ut_lstm_backward_seq`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1985) | `ut_tensor * ut_lstm_backward_seq ( ut_lstm * l , ut_lstm_seq_cache * cache , ut_tensor * grad_h_seq , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db )` |
| [`tensor\ut_lstm_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1931) | `void ut_lstm_cache_free ( ut_lstm_cache * c )` |
| [`tensor\ut_lstm_forward_seq`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1946) | `ut_tensor * ut_lstm_forward_seq ( ut_lstm * l , ut_tensor * x_seq , ut_tensor * h0 , ut_tensor * c0 , ut_lstm_seq_cache * cache , ut_tensor * * h_n , ut_tensor * * c_n )` |
| [`tensor\ut_lstm_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1936) | `void ut_lstm_free ( ut_lstm * l )` |
| [`tensor\ut_lstm_seq_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2013) | `void ut_lstm_seq_cache_free ( ut_lstm_seq_cache * c )` |
| [`tensor\ut_lstm_step`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1804) | `ut_tensor * ut_lstm_step ( ut_lstm * l , ut_tensor * x , ut_tensor * h_prev , ut_tensor * c_prev , ut_tensor * * c_out , ut_lstm_cache * cache )` |
| [`tensor\ut_matmul`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1250) | `ut_tensor * ut_matmul ( ut_tensor * a , ut_tensor * b )` |
| [`tensor\ut_matmul_t`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1301) | `static ut_tensor * ut_matmul_t ( ut_tensor * a , ut_tensor * b , bool ta , bool tb )` |
| [`tensor\ut_maxpool2d`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2643) | `ut_tensor * ut_maxpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad , ut_maxpool2d_cache * cache )` |
| [`tensor\ut_maxpool2d_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2675) | `ut_tensor * ut_maxpool2d_backward ( ut_maxpool2d_cache * cache , ut_tensor * grad_out )` |
| [`tensor\ut_maxpool2d_cache_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2684) | `void ut_maxpool2d_cache_free ( ut_maxpool2d_cache * c )` |
| [`tensor\ut_metal_ctx`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L887) | `void * ut_metal_ctx ( void )` |
| [`tensor\ut_mse`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2808) | `float ut_mse ( ut_tensor * pred , ut_tensor * target , ut_tensor * grad_in )` |
| [`tensor\ut_mul`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1211) | `ut_tensor * ut_mul ( ut_tensor * a , ut_tensor * b )` |
| [`tensor\ut_neg`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1201) | `ut_tensor * ut_neg ( ut_tensor * a )` |
| [`tensor\ut_randn`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1007) | `ut_tensor * ut_randn ( int ndim , int * dim , float mean , float stddev , ut_dev dev )` |
| [`tensor\ut_relu`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1205) | `ut_tensor * ut_relu ( ut_tensor * a )` |
| [`tensor\ut_relu6`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1206) | `ut_tensor * ut_relu6 ( ut_tensor * a )` |
| [`tensor\ut_relu6_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1409) | `ut_tensor * ut_relu6_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )` |
| [`tensor\ut_relu_backward`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1390) | `ut_tensor * ut_relu_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )` |
| [`tensor\ut_reshape`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1067) | `void ut_reshape ( ut_tensor * t , int ndim , const int * dims )` |
| [`tensor\ut_retain`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1052) | `ut_tensor * ut_retain ( ut_tensor * t )` |
| [`tensor\ut_scale`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1213) | `ut_tensor * ut_scale ( ut_tensor * a , float s )` |
| [`tensor\ut_sgd_alloc`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2826) | `ut_sgd ut_sgd_alloc ( ut_tensor * * params , int n , float lr , float mom )` |
| [`tensor\ut_sgd_free`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2869) | `void ut_sgd_free ( ut_sgd * o )` |
| [`tensor\ut_sgd_step`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2849) | `void ut_sgd_step ( ut_sgd * o , float clip )` |
| [`tensor\ut_sgd_zero`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2844) | `void ut_sgd_zero ( ut_sgd * o )` |
| [`tensor\ut_shape_new`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L932) | `ut_shape ut_shape_new ( int ndim , const int * dim )` |
| [`tensor\ut_sigmoid`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1203) | `ut_tensor * ut_sigmoid ( ut_tensor * a )` |
| [`tensor\ut_softmax`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L2739) | `ut_tensor * ut_softmax ( ut_tensor * t , int dim )` |
| [`tensor\ut_sub`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1210) | `ut_tensor * ut_sub ( ut_tensor * a , ut_tensor * b )` |
| [`tensor\ut_sync_cpu`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L944) | `void ut_sync_cpu ( ut_tensor * t )` |
| [`tensor\ut_sync_gpu`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L959) | `void ut_sync_gpu ( ut_tensor * t )` |
| [`tensor\ut_tanh`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1204) | `ut_tensor * ut_tanh ( ut_tensor * a )` |
| [`tensor\ut_to_device`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L965) | `void ut_to_device ( ut_tensor * t , ut_dev dev )` |
| [`tensor\ut_transpose`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1073) | `ut_tensor * ut_transpose ( ut_tensor * t , int dim0 , int dim1 )` |
| [`tensor\ut_view`](../../third_party/lmx_c99_compact/vendor/utensil/utensil.h#L1054) | `ut_tensor * ut_view ( ut_tensor * t , int ndim , const int * dim )` |

[All operator groups](../operators.en.md)
