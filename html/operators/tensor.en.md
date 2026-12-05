# Tensors

Tensors — the mint and utensil libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `t` | Tensor with shape and storage; `retain` keeps a reference, `clone` copies data, `free` releases a reference. |
| `ndim`, `dim` | Axis count and dimension array; element count is their product. |
| `dev` | CPU/GPU storage/compute device for the new or transferred tensor. |
| `data`, `in`, `out` | Initial values or tensor read/write streams. |

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2040)
- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2334)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2310)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2298)
- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2170)
- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1212)
- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1330)
- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1618)
- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1630)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1791)
- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1835)
- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2247)

<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

| Arguments | Meaning and use |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Input tensor or array of `num_inputs` tensors to concatenate. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Axis count and new dimensions; reshape preserves element count. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Selected axes, axis count, slice bounds and strides. |
| `target_height`, `target_width`, `splits`, `n_split` | Resized image dimensions or split lengths and split count. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1711)
- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2361)
- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensors_mint.lm3#L524)
- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L593)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1045)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1070)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1084)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1101)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1117)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1129)
- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2156)
- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2347)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1123)
- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L951)
- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2182)
- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L936)
- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L966)
- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L981)
- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1023)
- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1038)
- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1094)
- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensors_mint.lm3#L482)
- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensors_mint.lm3#L556)
- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensors_mint.lm3#L569)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L607)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensors_mint.lm3#L673)
- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensors_mint.lm3#L824)
- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensors_mint.lm3#L890)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensors_mint.lm3#L971)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensors_mint.lm3#L983)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensors_mint.lm3#L995)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1031)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1058)
- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1142)
- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1199)
- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1521)
- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1606)
- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2065)
- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2078)
- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2285)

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

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Two matrices; the first matrix’s column count after transposition equals the second matrix’s row count. |
| `ta`, `tb` | Whether to transpose each operand before multiplication. |
| `m`, `n`, `k`, `c` | In `gemm`, output `c` is m×n and the product’s inner dimension is k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1137)
- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensors_mint.lm3#L689)
- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1970)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1983)


<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `model`, `name` | Model and the desired input/output name. |
| `x`, `t`, `w`, `b` | Input tensor, weights and bias; affine computes a matrix product and adds bias across output coordinates. |
| `l`, `cache`, `training` | Layer, retained intermediates and training mode. |
| `callbak`, `data`, `kind` | Custom-layer callback, its data and operation kind. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensors_mint.lm3#L495)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensors_mint.lm3#L636)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensors_mint.lm3#L648)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensors_mint.lm3#L771)
- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensors_mint.lm3#L796)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensors_mint.lm3#L810)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1303)


<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `input`, `t`, `axis` | Tensor and reduction axis. |
| `keep_dims` | Keeps the reduced axis with size 1. |
| `reduce_op`, `init_val` | Callback combining two values and initial accumulator value. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensors_mint.lm3#L702)
- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensors_mint.lm3#L731)
- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensors_mint.lm3#L745)
- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensors_mint.lm3#L837)
- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensors_mint.lm3#L903)


<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `shape`, `ndim` | Dimension array and axis count of a new tensor. |
| `value`, `values` | Common fill value or array of initial elements. |
| `t`, `model`, `l`, `c` | Tensor, model, layer or cache whose resources are released. |
| `dev` | Tensor-data storage device. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensors_mint.lm3#L759)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensors_mint.lm3#L917)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensors_mint.lm3#L930)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensors_mint.lm3#L944)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensors_mint.lm3#L957)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1007)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1262)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1291)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1318)


<a id="family-data"></a>
### Data and serialization

**Arguments:** `filename` — Serialized-model filename for reading/writing by the selected operation.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensors_mint.lm3#L784)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1019)


<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `l`, `d`, `dev` | LayerNorm state, last-axis size and parameter storage device. |
| `x`, `cache`, `c` | Input tensor and statistics cache for subsequent backward; `cache_free` releases it. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1724)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1753)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1765)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1779)


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `t`, `input` | Input tensor; `_inplace` forms modify its data. |
| `out`, `n` | Output array and element count in low-level forms. |
| `alpha` | Negative-part slope for LeakyReLU. |
| `axis`, `dim` | Softmax axis or last-dimension size in a vector form. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L995)
- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1009)
- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1052)
- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1066)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1080)
- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1109)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L660)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L853)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L865)
- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensors_mint.lm3#L877)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1671)
- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1683)
- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2106)
- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2118)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2260)
- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2272)
- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2322)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L468)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L509)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L538)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L581)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L716)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1226)
- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1342)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1362)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1396)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1408)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1422)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1434)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1469)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1481)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1495)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1534)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1568)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1580)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1594)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1645)
- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1695)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1998)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2028)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | LSTM state, input/hidden widths and device. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Single-step/sequence input and initial/previous hidden and cell states. |
| `h_n`, `c_n`, `c_out` | Final sequence states or the step’s new cell state. |
| `cache`, `c` | Retained backward intermediates; the respective `cache_free` operations release them. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1847)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1899)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1911)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1929)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1941)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1953)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `l` | Linear layer containing a weight matrix and bias. |
| `x` | Input tensor whose last dimension matches the layer’s input width; the result has the layer’s output width. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1822)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2051)
- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L621)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1156)
- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1174)
- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1186)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1242)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1275)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1380)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1453)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1507)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1552)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1657)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1737)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1806)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1861)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1882)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2015)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2130)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2143)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2195)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2210)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2222)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2235)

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

| Arguments | Meaning and use |
| --- | --- |
| `ndim`, `dim` | Axis count and dimensions of the tensor to create. |
| `mean`, `stddev` | Normal-distribution mean and standard deviation. |
| `dev` | Result storage device. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2090)

[All operator groups](../operators.en.md)
