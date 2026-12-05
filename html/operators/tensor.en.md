# Tensors

Tensors — the mint and utensil libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `tensor`.

A tensor combines stored values with a shape. Check axis sizes before selecting element-wise arithmetic, matrix multiplication or an axis reduction. Model operations also use layer parameters and intermediate state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mint | [Help](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L6) | A compact tensor and inference implementation whose shape metadata describes the number of scalar elements. |
| utensil | [Help](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L1070) | Tensor operations and neural-network utilities include a CPU mean-squared-error reduction with an optional gradient destination. |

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

| Arguments | Meaning and use |
| --- | --- |
| `t` | Tensor with shape and storage; `retain` keeps a reference, `clone` copies data, `free` releases a reference. |
| `ndim`, `dim` | Axis count and dimension array; element count is their product. |
| `dev` | CPU/GPU storage/compute device for the new or transferred tensor. |
| `data`, `in`, `out` | Initial values or tensor read/write streams. |

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L3243)
- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L3266)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L3264)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L3263)
- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L3253)
- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3185)
- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L3193)
- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L3213)
- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L3214)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3226)
- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L3229)
- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L3259)

<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

| Arguments | Meaning and use |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Input tensor or array of `num_inputs` tensors to concatenate. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Axis count and new dimensions; reshape preserves element count. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Selected axes, axis count, slice bounds and strides. |
| `target_height`, `target_width`, `splits`, `n_split` | Resized image dimensions or split lengths and split count. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L3220)
- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L3268)
- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L3134)
- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L3139)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L3173)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3175)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L3176)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L3177)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3178)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3179)
- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L3252)
- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L3267)

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `t`, `input` | Operand tensors; `mt_mul` is elementwise multiplication. |
| `out`, `n` | For low-level vector forms, output buffer and element count. |
| `mu`, `std` | Three means and standard deviations for RGB image standardization. |
| `alpha`, `beta`, `k`, `size` | Local response normalization coefficients and window size. |
| `pads`, `mode`, `x_scale`, `y_scale` | Padding/mode and image width/height scale factors. |

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L3128)
- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L3116)
- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L3254)
- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L3115)
- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L3117)
- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3118)
- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3121)
- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L3122)
- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3126)
- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L3131)
- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L3136)
- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3137)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L3140)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L3145)
- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3156)
- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3161)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L3167)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L3168)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L3169)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L3172)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L3174)
- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L3180)
- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L3184)
- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L3206)
- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3212)
- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3245)
- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L3246)
- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3262)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Example: `tensor\mt_tensor_count_element`

Count the elements of a CPU tensor with shape [2,3,4].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: tensor\mint\prepared\mt_tensor_count_element(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L64)


<a id="family-nn-matrix"></a>
### Matrix products

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Two matrices; the first matrix’s column count after transposition equals the second matrix’s row count. |
| `ta`, `tb` | Whether to transpose each operand before multiplication. |
| `m`, `n`, `k`, `c` | In `gemm`, output `c` is m×n and the product’s inner dimension is k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L3129)
- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L3146)
- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L3238)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L3239)


<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `model`, `name` | Model and the desired input/output name. |
| `x`, `t`, `w`, `b` | Input tensor, weights and bias; affine computes a matrix product and adds bias across output coordinates. |
| `l`, `cache`, `training` | Layer, retained intermediates and training mode. |
| `callbak`, `data`, `kind` | Custom-layer callback, its data and operation kind. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L3132)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L3142)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L3143)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L3152)
- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L3154)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L3155)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3191)


<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `input`, `t`, `axis` | Tensor and reduction axis. |
| `keep_dims` | Keeps the reduced axis with size 1. |
| `reduce_op`, `init_val` | Callback combining two values and initial accumulator value. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L3147)
- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L3149)
- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L3150)
- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L3157)
- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L3162)


<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `shape`, `ndim` | Dimension array and axis count of a new tensor. |
| `value`, `values` | Common fill value or array of initial elements. |
| `t`, `model`, `l`, `c` | Tensor, model, layer or cache whose resources are released. |
| `dev` | Tensor-data storage device. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L3151)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3163)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L3164)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L3165)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L3166)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L3170)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3188)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3190)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3192)


<a id="family-data"></a>
### Data and serialization

**Arguments:** `filename` — Serialized-model filename for reading/writing by the selected operation.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L3153)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L3171)


<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `l`, `d`, `dev` | LayerNorm state, last-axis size and parameter storage device. |
| `x`, `cache`, `c` | Input tensor and statistics cache for subsequent backward; `cache_free` releases it. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3221)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3223)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3224)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L3225)


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `t`, `input` | Input tensor; `_inplace` forms modify its data. |
| `out`, `n` | Output array and element count in low-level forms. |
| `alpha` | Negative-part slope for LeakyReLU. |
| `axis`, `dim` | Softmax axis or last-dimension size in a vector form. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3119)
- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L3120)
- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L3123)
- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L3124)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3125)
- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L3127)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3144)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3158)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3159)
- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L3160)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3217)
- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L3218)
- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L3248)
- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L3249)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3260)
- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L3261)
- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L3265)

<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `w`, `b` | Input tensor, convolution kernels and output-channel biases. |
| `in_c`, `out_c`, `c`, `kw`, `kh`, `kernel_size` | Input/output channels and kernel width/height or square-window size. |
| `stride`, `pad`, `pads`, `dilations`, `group` | Window stride, boundary padding, dilation and convolution group count. |
| `out_h`, `out_w` | Requested adaptive-pooling output dimensions. |
| `l`, `cache`, `bias`, `dev` | Layer state, backward cache, bias enablement during creation and storage device. |

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3130)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3133)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3135)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3138)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3148)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3186)
- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L3194)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3195)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3197)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3198)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3199)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3200)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3202)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3203)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3204)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3207)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3209)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3210)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3211)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3215)
- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L3219)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3240)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3242)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | LSTM state, input/hidden widths and device. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Single-step/sequence input and initial/previous hidden and cell states. |
| `h_n`, `c_n`, `c_out` | Final sequence states or the step’s new cell state. |
| `cache`, `c` | Retained backward intermediates; the respective `cache_free` operations release them. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3230)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3233)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L3234)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L3235)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3236)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L3237)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `l` | Linear layer containing a weight matrix and bias. |
| `x` | Input tensor whose last dimension matches the layer’s input width; the result has the layer’s output width. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3228)

<a id="purpose-training"></a>
## Training and gradients

A forward pass evaluates the model, a loss function compares it with the target, and a backward pass obtains gradients. Parameter updates use the selected algorithm and its state.

| Arguments | Meaning and use |
| --- | --- |
| `grad_out`, `grad_in` | Gradient with respect to layer output and destination for input gradient. |
| `l`, `cache`, `fwd_input` | Layer, cache and input retained from the corresponding forward pass. |
| `dW`, `db`, `dW_ih`, `dW_hh` | Output weight/bias gradients; LSTM separates input and recurrent weights. |
| `o`, `params`, `n`, `lr`, `clip` | Optimizer, array of n parameters, learning rate and gradient-clipping threshold. |
| `pred`, `target`, `t`, `scale` | Prediction, target tensor, mutable gradient and its scale. |

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L3244)
- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L3141)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3181)
- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L3182)
- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L3183)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3187)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3189)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3196)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3201)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L3205)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3208)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3216)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3222)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3227)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3231)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L3232)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3241)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3250)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3251)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3255)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L3256)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L3257)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L3258)

<a id="example-capi_39f1c95ba963d9cb"></a>
### Example: `tensor\ut_mse`

Compare prediction [1,3] with target [1,1]; the mean of squared differences is 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: tensor\utensil\prepared\ut_mse(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L70)


<a id="purpose-utilities"></a>
## Random-value generation

| Arguments | Meaning and use |
| --- | --- |
| `ndim`, `dim` | Axis count and dimensions of the tensor to create. |
| `mean`, `stddev` | Normal-distribution mean and standard deviation. |
| `dev` | Result storage device. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L3247)

[All operator groups](../operators.en.md)
