# NNabla operations

[All operator groups](../operators.en.md)

Group: `ml\nnabla`.

<a id="library-nnabla-c-runtime-nnabla-c-runtime"></a>
## NNabla C Runtime

Executes NNabla networks with explicit tensors and function contexts. The NNB format number is distinct from runtime version text and the operator API level.

[Library help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3) · [Operation catalog](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx)

### Example

Read the binary-format version expected by the pinned runtime before admitting a serialized network.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_ba13fbc7a4db6d45\invoke()
```

Conditions of this example:

- This fixed expected value applies to the retained runtime snapshot, whose NN\_BINARY\_FORMAT\_VERSION is 3; it is not a claim about future releases.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `lmx_nnabla_nnb.h`

| Operation | Reference and C signature |
| --- | --- |
| [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L27) | `int lmx_nnabla_initialize_nnb ( rt_context_pointer context , void * data , size_t size )` |
| [`ml\nnabla\lmx_nnabla_validate_nnb`](../../third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L26) | `int lmx_nnabla_validate_nnb ( const void * data , size_t size )` |

#### `nnablart/functions.h`

| Operation | Reference and C signature |
| --- | --- |
| [`ml\nnabla\allocate_abs_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2221) | `rt_function_error_t allocate_abs_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_add2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1415) | `rt_function_error_t allocate_add2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_add_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1556) | `rt_function_error_t allocate_add_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L107) | `rt_function_error_t allocate_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_average_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L417) | `rt_function_error_t allocate_average_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_batch_matmul_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2280) | `rt_function_error_t allocate_batch_matmul_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_batch_normalization_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L926) | `rt_function_error_t allocate_batch_normalization_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3968) | `rt_function_error_t allocate_binary_connect_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3993) | `rt_function_error_t allocate_binary_connect_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3934) | `rt_function_error_t allocate_binary_sigmoid_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_tanh_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3947) | `rt_function_error_t allocate_binary_tanh_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4015) | `rt_function_error_t allocate_binary_weight_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4040) | `rt_function_error_t allocate_binary_weight_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_celu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L709) | `rt_function_error_t allocate_celu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_concatenate_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2513) | `rt_function_error_t allocate_concatenate_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L205) | `rt_function_error_t allocate_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_crelu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L689) | `rt_function_error_t allocate_crelu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_deconvolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L304) | `rt_function_error_t allocate_deconvolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L279) | `rt_function_error_t allocate_depthwise_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_div2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1517) | `rt_function_error_t allocate_div2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_dropout_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3348) | `rt_function_error_t allocate_dropout_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_elu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L650) | `rt_function_error_t allocate_elu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_exp_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2234) | `rt_function_error_t allocate_exp_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_flip_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2715) | `rt_function_error_t allocate_flip_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_identity_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2260) | `rt_function_error_t allocate_identity_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_leaky_relu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L593) | `rt_function_error_t allocate_leaky_relu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_log_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2247) | `rt_function_error_t allocate_log_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_matrix_diag_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2817) | `rt_function_error_t allocate_matrix_diag_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2830) | `rt_function_error_t allocate_matrix_diag_part_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_max_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L393) | `rt_function_error_t allocate_max_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_maximum2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1704) | `rt_function_error_t allocate_maximum2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_maximum_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1742) | `rt_function_error_t allocate_maximum_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_mean_subtraction_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1158) | `rt_function_error_t allocate_mean_subtraction_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_minimum2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1691) | `rt_function_error_t allocate_minimum2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_minimum_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1723) | `rt_function_error_t allocate_minimum_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_mul2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1485) | `rt_function_error_t allocate_mul2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_mul_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1576) | `rt_function_error_t allocate_mul_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_pad_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2601) | `rt_function_error_t allocate_pad_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_pow2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1536) | `rt_function_error_t allocate_pow2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_pow_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1596) | `rt_function_error_t allocate_pow_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_prelu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L728) | `rt_function_error_t allocate_prelu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_r_div_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1634) | `rt_function_error_t allocate_r_div_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1653) | `rt_function_error_t allocate_r_pow_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1615) | `rt_function_error_t allocate_r_sub_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_relu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L573) | `rt_function_error_t allocate_relu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_reshape_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2784) | `rt_function_error_t allocate_reshape_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_round_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2293) | `rt_function_error_t allocate_round_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_selu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L670) | `rt_function_error_t allocate_selu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_shift_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2742) | `rt_function_error_t allocate_shift_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_sigmoid_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L528) | `rt_function_error_t allocate_sigmoid_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_sign_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1678) | `rt_function_error_t allocate_sign_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_slice_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2572) | `rt_function_error_t allocate_slice_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_softmax_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L612) | `rt_function_error_t allocate_softmax_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_split_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2532) | `rt_function_error_t allocate_split_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_stack_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2551) | `rt_function_error_t allocate_stack_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_sub2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1466) | `rt_function_error_t allocate_sub2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_sum_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1217) | `rt_function_error_t allocate_sum_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_sum_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L454) | `rt_function_error_t allocate_sum_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_swish_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L541) | `rt_function_error_t allocate_swish_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_tanh_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L554) | `rt_function_error_t allocate_tanh_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_transpose_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2620) | `rt_function_error_t allocate_transpose_local_context ( rt_function_t * f )` |
| [`ml\nnabla\allocate_unpooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L474) | `rt_function_error_t allocate_unpooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\exec_abs`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2227) | `rt_function_error_t exec_abs ( rt_function_t * f )` |
| [`ml\nnabla\exec_add2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1421) | `rt_function_error_t exec_add2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_add_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1562) | `rt_function_error_t exec_add_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_affine`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L113) | `rt_function_error_t exec_affine ( rt_function_t * f )` |
| [`ml\nnabla\exec_average_pooling`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L423) | `rt_function_error_t exec_average_pooling ( rt_function_t * f )` |
| [`ml\nnabla\exec_batch_matmul`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2286) | `rt_function_error_t exec_batch_matmul ( rt_function_t * f )` |
| [`ml\nnabla\exec_batch_normalization`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L932) | `rt_function_error_t exec_batch_normalization ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_connect_affine`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3974) | `rt_function_error_t exec_binary_connect_affine ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_connect_convolution`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4000) | `rt_function_error_t exec_binary_connect_convolution ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_sigmoid`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3940) | `rt_function_error_t exec_binary_sigmoid ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_tanh`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3953) | `rt_function_error_t exec_binary_tanh ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_weight_affine`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4021) | `rt_function_error_t exec_binary_weight_affine ( rt_function_t * f )` |
| [`ml\nnabla\exec_binary_weight_convolution`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4047) | `rt_function_error_t exec_binary_weight_convolution ( rt_function_t * f )` |
| [`ml\nnabla\exec_celu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L715) | `rt_function_error_t exec_celu ( rt_function_t * f )` |
| [`ml\nnabla\exec_concatenate`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2519) | `rt_function_error_t exec_concatenate ( rt_function_t * f )` |
| [`ml\nnabla\exec_convolution`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L211) | `rt_function_error_t exec_convolution ( rt_function_t * f )` |
| [`ml\nnabla\exec_crelu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L695) | `rt_function_error_t exec_crelu ( rt_function_t * f )` |
| [`ml\nnabla\exec_deconvolution`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L310) | `rt_function_error_t exec_deconvolution ( rt_function_t * f )` |
| [`ml\nnabla\exec_depthwise_convolution`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L285) | `rt_function_error_t exec_depthwise_convolution ( rt_function_t * f )` |
| [`ml\nnabla\exec_div2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1523) | `rt_function_error_t exec_div2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_dropout`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3354) | `rt_function_error_t exec_dropout ( rt_function_t * f )` |
| [`ml\nnabla\exec_elu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L656) | `rt_function_error_t exec_elu ( rt_function_t * f )` |
| [`ml\nnabla\exec_exp`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2240) | `rt_function_error_t exec_exp ( rt_function_t * f )` |
| [`ml\nnabla\exec_flip`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2721) | `rt_function_error_t exec_flip ( rt_function_t * f )` |
| [`ml\nnabla\exec_identity`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2266) | `rt_function_error_t exec_identity ( rt_function_t * f )` |
| [`ml\nnabla\exec_leaky_relu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L599) | `rt_function_error_t exec_leaky_relu ( rt_function_t * f )` |
| [`ml\nnabla\exec_log`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2253) | `rt_function_error_t exec_log ( rt_function_t * f )` |
| [`ml\nnabla\exec_matrix_diag`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2823) | `rt_function_error_t exec_matrix_diag ( rt_function_t * f )` |
| [`ml\nnabla\exec_matrix_diag_part`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2836) | `rt_function_error_t exec_matrix_diag_part ( rt_function_t * f )` |
| [`ml\nnabla\exec_max_pooling`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L399) | `rt_function_error_t exec_max_pooling ( rt_function_t * f )` |
| [`ml\nnabla\exec_maximum2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1710) | `rt_function_error_t exec_maximum2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_maximum_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1748) | `rt_function_error_t exec_maximum_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_mean_subtraction`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1164) | `rt_function_error_t exec_mean_subtraction ( rt_function_t * f )` |
| [`ml\nnabla\exec_minimum2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1697) | `rt_function_error_t exec_minimum2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_minimum_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1729) | `rt_function_error_t exec_minimum_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_mul2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1491) | `rt_function_error_t exec_mul2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_mul_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1582) | `rt_function_error_t exec_mul_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_pad`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2607) | `rt_function_error_t exec_pad ( rt_function_t * f )` |
| [`ml\nnabla\exec_pow2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1542) | `rt_function_error_t exec_pow2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_pow_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1602) | `rt_function_error_t exec_pow_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_prelu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L734) | `rt_function_error_t exec_prelu ( rt_function_t * f )` |
| [`ml\nnabla\exec_r_div_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1640) | `rt_function_error_t exec_r_div_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_r_pow_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1659) | `rt_function_error_t exec_r_pow_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_r_sub_scalar`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1621) | `rt_function_error_t exec_r_sub_scalar ( rt_function_t * f )` |
| [`ml\nnabla\exec_relu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L579) | `rt_function_error_t exec_relu ( rt_function_t * f )` |
| [`ml\nnabla\exec_reshape`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2790) | `rt_function_error_t exec_reshape ( rt_function_t * f )` |
| [`ml\nnabla\exec_round`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2299) | `rt_function_error_t exec_round ( rt_function_t * f )` |
| [`ml\nnabla\exec_selu`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L676) | `rt_function_error_t exec_selu ( rt_function_t * f )` |
| [`ml\nnabla\exec_shift`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2748) | `rt_function_error_t exec_shift ( rt_function_t * f )` |
| [`ml\nnabla\exec_sigmoid`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L534) | `rt_function_error_t exec_sigmoid ( rt_function_t * f )` |
| [`ml\nnabla\exec_sign`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1684) | `rt_function_error_t exec_sign ( rt_function_t * f )` |
| [`ml\nnabla\exec_slice`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2578) | `rt_function_error_t exec_slice ( rt_function_t * f )` |
| [`ml\nnabla\exec_softmax`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L618) | `rt_function_error_t exec_softmax ( rt_function_t * f )` |
| [`ml\nnabla\exec_split`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2538) | `rt_function_error_t exec_split ( rt_function_t * f )` |
| [`ml\nnabla\exec_stack`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2557) | `rt_function_error_t exec_stack ( rt_function_t * f )` |
| [`ml\nnabla\exec_sub2`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1472) | `rt_function_error_t exec_sub2 ( rt_function_t * f )` |
| [`ml\nnabla\exec_sum`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1223) | `rt_function_error_t exec_sum ( rt_function_t * f )` |
| [`ml\nnabla\exec_sum_pooling`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L460) | `rt_function_error_t exec_sum_pooling ( rt_function_t * f )` |
| [`ml\nnabla\exec_swish`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L547) | `rt_function_error_t exec_swish ( rt_function_t * f )` |
| [`ml\nnabla\exec_tanh`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L560) | `rt_function_error_t exec_tanh ( rt_function_t * f )` |
| [`ml\nnabla\exec_transpose`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2626) | `rt_function_error_t exec_transpose ( rt_function_t * f )` |
| [`ml\nnabla\exec_unpooling`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L480) | `rt_function_error_t exec_unpooling ( rt_function_t * f )` |
| [`ml\nnabla\free_abs_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2224) | `rt_function_error_t free_abs_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_add2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1418) | `rt_function_error_t free_add2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_add_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1559) | `rt_function_error_t free_add_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L110) | `rt_function_error_t free_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_average_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L420) | `rt_function_error_t free_average_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_batch_matmul_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2283) | `rt_function_error_t free_batch_matmul_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_batch_normalization_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L929) | `rt_function_error_t free_batch_normalization_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_connect_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3971) | `rt_function_error_t free_binary_connect_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_connect_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3997) | `rt_function_error_t free_binary_connect_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_sigmoid_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3937) | `rt_function_error_t free_binary_sigmoid_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_tanh_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3950) | `rt_function_error_t free_binary_tanh_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_weight_affine_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4018) | `rt_function_error_t free_binary_weight_affine_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_binary_weight_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L4044) | `rt_function_error_t free_binary_weight_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_celu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L712) | `rt_function_error_t free_celu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_concatenate_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2516) | `rt_function_error_t free_concatenate_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L208) | `rt_function_error_t free_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_crelu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L692) | `rt_function_error_t free_crelu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_deconvolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L307) | `rt_function_error_t free_deconvolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_depthwise_convolution_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L282) | `rt_function_error_t free_depthwise_convolution_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_div2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1520) | `rt_function_error_t free_div2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_dropout_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L3351) | `rt_function_error_t free_dropout_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_elu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L653) | `rt_function_error_t free_elu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_exp_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2237) | `rt_function_error_t free_exp_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_flip_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2718) | `rt_function_error_t free_flip_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_identity_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2263) | `rt_function_error_t free_identity_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_leaky_relu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L596) | `rt_function_error_t free_leaky_relu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_log_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2250) | `rt_function_error_t free_log_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_matrix_diag_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2820) | `rt_function_error_t free_matrix_diag_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_matrix_diag_part_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2833) | `rt_function_error_t free_matrix_diag_part_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_max_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L396) | `rt_function_error_t free_max_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_maximum2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1707) | `rt_function_error_t free_maximum2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_maximum_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1745) | `rt_function_error_t free_maximum_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_mean_subtraction_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1161) | `rt_function_error_t free_mean_subtraction_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_minimum2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1694) | `rt_function_error_t free_minimum2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_minimum_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1726) | `rt_function_error_t free_minimum_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_mul2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1488) | `rt_function_error_t free_mul2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_mul_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1579) | `rt_function_error_t free_mul_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_pad_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2604) | `rt_function_error_t free_pad_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_pow2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1539) | `rt_function_error_t free_pow2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_pow_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1599) | `rt_function_error_t free_pow_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_prelu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L731) | `rt_function_error_t free_prelu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_r_div_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1637) | `rt_function_error_t free_r_div_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_r_pow_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1656) | `rt_function_error_t free_r_pow_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_r_sub_scalar_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1618) | `rt_function_error_t free_r_sub_scalar_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_relu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L576) | `rt_function_error_t free_relu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_reshape_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2787) | `rt_function_error_t free_reshape_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_round_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2296) | `rt_function_error_t free_round_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_selu_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L673) | `rt_function_error_t free_selu_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_shift_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2745) | `rt_function_error_t free_shift_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_sigmoid_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L531) | `rt_function_error_t free_sigmoid_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_sign_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1681) | `rt_function_error_t free_sign_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_slice_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2575) | `rt_function_error_t free_slice_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_softmax_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L615) | `rt_function_error_t free_softmax_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_split_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2535) | `rt_function_error_t free_split_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_stack_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2554) | `rt_function_error_t free_stack_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_sub2_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1469) | `rt_function_error_t free_sub2_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_sum_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L1220) | `rt_function_error_t free_sum_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_sum_pooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L457) | `rt_function_error_t free_sum_pooling_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_swish_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L544) | `rt_function_error_t free_swish_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_tanh_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L557) | `rt_function_error_t free_tanh_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_transpose_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L2623) | `rt_function_error_t free_transpose_local_context ( rt_function_t * f )` |
| [`ml\nnabla\free_unpooling_local_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/functions.h#L477) | `rt_function_error_t free_unpooling_local_context ( rt_function_t * f )` |

#### `nnablart/runtime.h`

| Operation | Reference and C signature |
| --- | --- |
| [`ml\nnabla\rt_add_callback`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L164) | Add callback function to runtime context. `rt_return_value_t rt_add_callback ( rt_context_pointer context , nn_function_type_t type , rt_return_value_t ( * allocate_local_context ) ( nn_network_t * net , void * function_context ) )` |
| [`ml\nnabla\rt_allocate_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L157) | `rt_return_value_t rt_allocate_context ( rt_context_pointer * context )` |
| [`ml\nnabla\rt_c_runtime_version`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L317) | return c runtime version string `const char * const rt_c_runtime_version ( void )` |
| [`ml\nnabla\rt_forward`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L295) | Execute feed forward calculation. `rt_return_value_t rt_forward ( rt_context_pointer context )` |
| [`ml\nnabla\rt_free_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L208) | `rt_return_value_t rt_free_context ( rt_context_pointer * context )` |
| [`ml\nnabla\rt_initialize_context`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L202) | Initialize runtime context with parsing nn\_network\_t. `rt_return_value_t rt_initialize_context ( rt_context_pointer context , nn_network_t * network )` |
| [`ml\nnabla\rt_input_buffer`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L240) | Get input buffer at index `void * rt_input_buffer ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_input_dimension`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L225) | Get dimension of input data at index `int rt_input_dimension ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_input_shape`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L232) | Shape size at shape\_index. `int rt_input_shape ( rt_context_pointer context , size_t index , size_t shape_index )` |
| [`ml\nnabla\rt_input_size`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L219) | Size of input data at index `int rt_input_size ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_input_variable`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L281) | Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. `nn_variable_t * rt_input_variable ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_nnabla_version`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L314) | return nnabla version string `const char * const rt_nnabla_version ( void )` |
| [`ml\nnabla\rt_nnb_revision`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L323) | `const char * const rt_nnb_revision ( void )` |
| [`ml\nnabla\rt_nnb_version`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L320) | return nnb version number `const int rt_nnb_version ( void )` |
| [`ml\nnabla\rt_num_of_input`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L213) | Get number of network inputs. `int rt_num_of_input ( rt_context_pointer context )` |
| [`ml\nnabla\rt_num_of_output`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L245) | Get number of network outputs. `int rt_num_of_output ( rt_context_pointer context )` |
| [`ml\nnabla\rt_output_buffer`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L272) | Get output buffer at index `void * rt_output_buffer ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_output_dimension`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L257) | Get dimension of output data at index `int rt_output_dimension ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_output_shape`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L264) | Shape size at shape\_index. `int rt_output_shape ( rt_context_pointer context , size_t index , size_t shape_index )` |
| [`ml\nnabla\rt_output_size`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L251) | Size of output data at index `int rt_output_size ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_output_variable`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L290) | Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. `nn_variable_t * rt_output_variable ( rt_context_pointer context , size_t index )` |
| [`ml\nnabla\rt_set_free`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L311) | `void rt_set_free ( void ( * user_free ) ( void * ptr ) )` |
| [`ml\nnabla\rt_set_malloc`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L307) | `void rt_set_malloc ( void * ( * user_malloc ) ( size_t size ) )` |
| [`ml\nnabla\rt_set_variable_free`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L303) | `void rt_set_variable_free ( void ( * user_free ) ( void * ptr ) )` |
| [`ml\nnabla\rt_set_variable_malloc`](../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime/include/nnablart/runtime.h#L299) | `void rt_set_variable_malloc ( void * ( * user_malloc ) ( size_t size ) )` |

[All operator groups](../operators.en.md)
