# Tensors

Tensors — the mint and utensil libraries.

[All operator groups](../operators.en.md)

Group: `tensor`.

A tensor combines stored values with a shape. Check axis sizes before selecting element-wise arithmetic, matrix multiplication or an axis reduction. Model operations also use layer parameters and intermediate state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mint | [Help](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Adapters](../../docs/core_catalog/bindings/tensors_mint.lm3) | A compact tensor and inference implementation whose shape metadata describes the number of scalar elements. |
| utensil | [Help](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Adapters](../../docs/core_catalog/bindings/tensors_utensil.lm3) | Tensor operations and neural-network utilities include a CPU mean-squared-error reduction with an optional gradient destination. |

## Contents

- [Tensors, memory and serialization](#purpose-storage)
- [Shapes and axis permutations](#purpose-shape)
- [Elementwise and matrix calculations](#purpose-arithmetic)
- [Activations](#purpose-activation)
- [Convolution and pooling](#purpose-convolution)
- [Recurrent layers](#purpose-recurrent)
- [Model construction and execution](#purpose-model)
- [Training and gradients](#purpose-training)
- [Random-value generation](#purpose-utilities)

<a id="purpose-storage"></a>
## Tensors, memory and serialization

- `tensor\ut_metal_ctx`
- `tensor\ut_to_device`
- `tensor\ut_sync_gpu`
- `tensor\ut_sync_cpu`
- `tensor\ut_retain`
- `tensor\ut_alloc`
- `tensor\ut_clone`
- `tensor\ut_free`
- `tensor\ut_from_data`
- `tensor\ut_linear_alloc`
- `tensor\ut_linear_free`
- `tensor\ut_shape_new`

<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

- `tensor\ut_index`
- `tensor\ut_view`
- `tensor\mt_concat`
- `tensor\mt_image_resize`
- `tensor\mt_tensor_permute_dims`
- `tensor\mt_tensor_reshape_inplace`
- `tensor\mt_tensor_slice`
- `tensor\mt_tensor_split`
- `tensor\mt_tensor_squeeze_inplace`
- `tensor\mt_tensor_unsqueeze_inplace`
- `tensor\ut_reshape`
- `tensor\ut_transpose`

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

- `tensor\ew_unary`
- `tensor\ew_binary`
- `tensor\ut_scale`
- `tensor\ew_add`
- `tensor\ew_div`
- `tensor\ew_exp`
- `tensor\ew_mul`
- `tensor\ew_neg`
- `tensor\ew_sub`
- `tensor\mt_add`
- `tensor\mt_div`
- `tensor\mt_exp`
- `tensor\mt_image_standardize`
- `tensor\mt_local_response_norm`
- `tensor\mt_mul`
- `tensor\mt_sub`
- `tensor\mt_tensor_clone`
- `tensor\mt_tensor_count_element`
- `tensor\mt_tensor_debug_info`
- `tensor\mt_tensor_pad`
- `tensor\mt_tensor_print`
- `tensor\mt_upsample`
- `tensor\ut_add`
- `tensor\ut_div`
- `tensor\ut_exp`
- `tensor\ut_mul`
- `tensor\ut_neg`
- `tensor\ut_sub`

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Example: `tensor\mt_tensor_count_element`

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
| `arg_t` | A live CPU mt_tensor with ndim=3, shape=[2,3,4] and valid fixture-owned tensor storage. |

Conditions of this example:

- Build the actual CPU implementation once with MT_IMPLEMENTATION; a declaration-only include is insufficient.
- Use nonnegative dimensions whose product fits int; this fixture does not invoke GPU stubs.
- The fixture owns the tensor and frees it using mint's matching allocator API after the count.

The example check expects: `24`.

[LMX example](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L63)


<a id="family-nn-matrix"></a>
### Matrix products

- `tensor\gemm`
- `tensor\mt_matmul`
- `tensor\ut_matmul`
- `tensor\ut_matmul_t`


<a id="family-layer"></a>
### Layers and model execution

- `tensor\mt_affine`
- `tensor\mt_layer_debug_info`
- `tensor\mt_layer_kind_to_string`
- `tensor\mt_model_get_output`
- `tensor\mt_model_run`
- `tensor\mt_model_set_input`
- `tensor\ut_batchnorm2d_forward`


<a id="family-nn-reduce"></a>
### Axis reductions

- `tensor\mt_max`
- `tensor\mt_mean`
- `tensor\mt_min`
- `tensor\mt_reduce`
- `tensor\mt_sum`


<a id="family-allocate"></a>
### Storage preparation and release

- `tensor\mt_model_free`
- `tensor\mt_tensor_alloc`
- `tensor\mt_tensor_alloc_fill`
- `tensor\mt_tensor_alloc_random`
- `tensor\mt_tensor_alloc_values`
- `tensor\mt_tensor_free`
- `tensor\ut_batchnorm2d_alloc`
- `tensor\ut_batchnorm2d_cache_free`
- `tensor\ut_batchnorm2d_free`


<a id="family-data"></a>
### Data and serialization

- `tensor\mt_model_load`
- `tensor\mt_tensor_load_image`


<a id="family-nn-normalize"></a>
### Normalization

- `tensor\ut_layernorm_alloc`
- `tensor\ut_layernorm_cache_free`
- `tensor\ut_layernorm_forward`
- `tensor\ut_layernorm_free`


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.

- `tensor\ew_hardsigmoid`
- `tensor\ew_hardswish`
- `tensor\ew_relu`
- `tensor\ew_relu6`
- `tensor\ew_sigmoid`
- `tensor\ew_tanh`
- `tensor\mt_leaky_relu_inplace`
- `tensor\mt_relu_inplace`
- `tensor\mt_sigmoid_inplace`
- `tensor\mt_softmax`
- `tensor\ut_hardsigmoid`
- `tensor\ut_hardswish`
- `tensor\ut_relu`
- `tensor\ut_relu6`
- `tensor\ut_sigmoid`
- `tensor\ut_softmax`
- `tensor\ut_tanh`

<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

- `tensor\mt_adaptive_avg_pool_2d`
- `tensor\mt_avg_pool_2d`
- `tensor\mt_convolve_2d`
- `tensor\mt_global_avg_pool_2d`
- `tensor\mt_maxpool_2d`
- `tensor\ut_avgpool2d`
- `tensor\ut_col2im`
- `tensor\ut_conv1d_alloc`
- `tensor\ut_conv1d_cache_free`
- `tensor\ut_conv1d_forward`
- `tensor\ut_conv1d_free`
- `tensor\ut_conv2d_alloc`
- `tensor\ut_conv2d_cache_free`
- `tensor\ut_conv2d_forward`
- `tensor\ut_conv2d_free`
- `tensor\ut_dwconv2d_alloc`
- `tensor\ut_dwconv2d_cache_free`
- `tensor\ut_dwconv2d_forward`
- `tensor\ut_dwconv2d_free`
- `tensor\ut_global_avgpool2d`
- `tensor\ut_im2col`
- `tensor\ut_maxpool2d`
- `tensor\ut_maxpool2d_cache_free`

<a id="purpose-recurrent"></a>
## Recurrent layers

- `tensor\ut_lstm_alloc`
- `tensor\ut_lstm_cache_free`
- `tensor\ut_lstm_forward_seq`
- `tensor\ut_lstm_free`
- `tensor\ut_lstm_seq_cache_free`
- `tensor\ut_lstm_step`

<a id="purpose-model"></a>
## Model construction and execution

- `tensor\ut_linear_forward`

<a id="purpose-training"></a>
## Training and gradients

A forward pass evaluates the model, a loss function compares it with the target, and a backward pass obtains gradients. Parameter updates use the selected algorithm and its state.

- `tensor\ut_mse`
- `tensor\mt_instance_normalize`
- `tensor\ut_adam_alloc`
- `tensor\ut_adam_free`
- `tensor\ut_adam_step`
- `tensor\ut_avgpool2d_backward`
- `tensor\ut_batchnorm2d_backward`
- `tensor\ut_conv1d_backward`
- `tensor\ut_conv2d_backward`
- `tensor\ut_cross_entropy`
- `tensor\ut_dwconv2d_backward`
- `tensor\ut_global_avgpool2d_backward`
- `tensor\ut_layernorm_backward`
- `tensor\ut_linear_backward`
- `tensor\ut_lstm_backward`
- `tensor\ut_lstm_backward_seq`
- `tensor\ut_maxpool2d_backward`
- `tensor\ut_relu6_backward`
- `tensor\ut_relu_backward`
- `tensor\ut_sgd_alloc`
- `tensor\ut_sgd_free`
- `tensor\ut_sgd_step`
- `tensor\ut_sgd_zero`

<a id="example-capi_39f1c95ba963d9cb"></a>
### Example: `tensor\ut_mse`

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
| `arg_pred` | A live two-element UT_CPU tensor with data [1.0,3.0]. |
| `arg_target` | A distinct live UT_CPU tensor of the same shape with data [1.0,1.0]. |
| `arg_grad_in` | An admitted null ut_tensor pointer, selecting loss calculation without a gradient output. |

Conditions of this example:

- Compile the implementation-bearing utensil header in one translation unit and select UT_CPU.
- Both inputs have the same nonzero element count. No Metal/GPU stub is used.
- The inputs are borrowed; the fixture releases both tensors with the library's reference-count/lifetime API after the call.

The example check expects: `2.0`.

[LMX example](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L69)


<a id="purpose-utilities"></a>
## Random-value generation

- `tensor\ut_randn`

[All operator groups](../operators.en.md)
