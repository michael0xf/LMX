# Machine learning

Machine learning — the Genann, KANN, Neural Network (afan0918), NNoM and Tinn libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml`.

Working with a model involves preparing data and network structure, running a forward calculation, and, for training, computing loss and updating parameters. Tensor shapes, value types and intermediate storage follow the particular model.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Genann | [Help](../../docs/core_catalog/bindings/genann_genann.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L330) | genann implements small fully connected neural networks with selectable activation callbacks. |
| KANN | [Help](../../docs/core_catalog/bindings/kann_kann.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L615) | Build computational graphs for neural networks and automatic differentiation with explicit node dimensions. |
| Neural Network (afan0918) | [Help](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L10) | Build and train dense neural networks; the scalar error helper computes half the squared output difference. |
| Tinn | [Help](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L10917) | Train a one-hidden-layer neural network whose Tinn struct contains pointers to mutable weights and activation buffers. |
| NNoM | [Help](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L6577) | Small neural-network inference for embedded systems. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `genann_act_linear` with a `BridgeData\CallResult` result](../../docs/core_catalog/signatures/examples/usage.lm2#L13)
- [Binding `LinearActivation\apply` to the `genann_actfun` signature](../../docs/core_catalog/signatures/examples/usage.lm2#L33)
- [Creating a callback adapter for `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm2#L54)

### Calling a linear activation

Supply a prepared context and `ann` pointer. A named signature binds the arguments to the adapter method, which returns `BridgeData\CallResult`. Linear activation preserves its input: `3.25` produces `3.25`.

```lmx
TypedSignatureExample:
    @: context
    @BridgeAbi\Pointer: ann
    double: value
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear @ml\genann_act_linear
        return: linear(context := context, arg_ann := ann, arg_a := value)
```

### An LMX method with a callback signature

`LinearActivation\apply` is an ordinary LMX method that returns its numeric argument. `CallbackSignatureExample` binds it to `genann_actfun` and calls it through that name.

```lmx
LinearActivation:
    @BridgeAbi\Pointer: arg_ann
    double: arg_a
    return: double
    apply:
        return: arg_a

CallbackSignatureExample:
    @BridgeAbi\Pointer: ann
    double: value
    return: double
    run:
        @C99Signatures_genann_genann\Callbacks\genann_actfun: activation @LinearActivation\apply
        return: activation(arg_ann := ann, arg_a := value)
```

### Creating a callback adapter

The same method is passed to the adapter by address. `nativeSignature` supplies the native signature; `owner` and `lifetime` specify callback ownership and lifetime.

```lmx
CallbackAdapterExample:
    @BridgeAbi\Signature: nativeSignature
    @: context
    @: owner
    []char: lifetime
    return: @BridgeSignatureAdapters\Callback
    make:
        throws: BridgeLowerError
        return: C99CallbackAdapter_capi_c92d533d3deca5f1\make(target := @LinearActivation\apply, nativeSignature := nativeSignature, context := context, owner := owner, lifetime := lifetime)
```

## Related groups

- [Embeddings](ml-embedding.en.md) — `ml\embedding`.
- [Neural-network computation](ml-nnabla.en.md) — `ml\nnabla`.

## Contents

- [Tensors, memory and serialization](#purpose-storage)
- [Shapes and axis permutations](#purpose-shape)
- [Elementwise and matrix calculations](#purpose-arithmetic)
- [Activations](#purpose-activation)
- [Convolution and pooling](#purpose-convolution)
- [Recurrent layers](#purpose-recurrent)
- [Model construction and execution](#purpose-model)
- [Training and gradients](#purpose-training)
- [Parameters and support operations](#purpose-utilities)

<a id="purpose-storage"></a>
## Tensors, memory and serialization


<a id="family-nn-pointwise"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `inputs`, `hidden_layers`, `hidden`, `outputs` | genann dimensions: input count, hidden-layer count, hidden width and output count. |
| `ann`, `a` | Source network for copying or network to bind data to. |
| `shape`, `p_in`, `p_out` | H×W×C shape and CHW↔HWC permutation buffers with equal element counts. |
| `num_dim`, `n_d`, `dim`, `shape`, `dec_bit`, `bitwidth` | Axis count, dimensions, fractional-bit count and element bit width of a tensor. |
| `src`, `des`, `offset`, `flag`, `x` | Copy source/destination, offset and flags; network input binding uses `x` as data addresses. |

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L11136)
- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L11178)
- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L11180)
- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L11195)
- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L11272)
- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L11273) — Copy internal values back to a node
- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L11282) — Bind float arrays to feed nodes
- [`ml\kann_new`](../../docs/core_catalog/bindings/ml.lm2#L11304) — Generate a network from a computational graph
- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L11305)
- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/ml.lm2#L11306)
- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/ml.lm2#L11307)
- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L11308)
- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L11309)
- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L11415)
- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L11421)
- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L11422)
- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L11460)
- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L11461)
- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L11462)
- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L11463)
- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L11464)
- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L11465)
- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L11466)
- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L11467)


<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Tensor, network, data set or RNN cell whose resources are released. |
| `p`, `size` | Block to free or new allocation size in bytes. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L11158)
- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L11179)
- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L11276)
- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L11278)
- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L11279)
- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L11417)
- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L11420)
- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L11448)
- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L11472)


<a id="family-data"></a>
### Data and serialization

| Arguments | Meaning and use |
| --- | --- |
| `ann` | Network to save; loading returns a newly created network. |
| `fn`, `path`, `fp`, `in`, `out` | Filename or open stream for reading/writing a model or data. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L11183)
- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L11186)
- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L11277)
- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L11301)
- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L11302)
- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L11314)
- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L11315)
- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L11473)
- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L11476)


<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.


<a id="family-nn-shape"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `Im_in`, `Im_out` | Input/output image arrays; CHW/HWC in the name specifies axis order. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Input width, height and channels; output width/height. Each buffer holds the product of its dimensions. |
| `padding_top`, `padding_bottom`, `padding_left`, `padding_right`, `pad` | Element counts at each edge for image padding or cropping. |
| `layer`, `config`, `axis` | Layer, configuration and selected shape-transformation axis. |

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L11088)
- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L11091)
- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L11094)
- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L11111)
- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L11140)
- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L11141)
- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L11142)
- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L11153)
- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L11154)
- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L11155)
- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L11167)
- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L11168)
- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L11169)
- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L11339)
- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L11340)
- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L11341)
- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L11342)
- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L11394)
- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L11395)
- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L11396)
- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L11397)
- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L11435)
- [`ml\reshape_free`](../../docs/core_catalog/bindings/ml.lm2#L11436)
- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L11437)
- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L11438)
- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L11478)
- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L11479)
- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L11480)


<a id="family-nn-pointwise-2"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `Im_in`, `Im_out` | Input/output image arrays; CHW/HWC in the name specifies axis order. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Input width, height and channels; output width/height. Each buffer holds the product of its dimensions. |
| `dim_kernel_x`, `dim_kernel_y` | Replication factors along width and height for upsampling. |
| `bufferA` | Low-level operation work storage, sized for the selected q7/q15 form and image shape. |

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11390)
- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11391)
- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11392)
- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11393)


<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.

| Arguments | Meaning and use |
| --- | --- |
| `pSrcA`, `pSrcB`, `p_src`, `pV`, `pM` | Input arrays; in fully-connected/vector–matrix forms, `pV` has `dim_vec` elements and `pM` has `num_of_rows × dim_vec`. |
| `pDst`, `p_dst`, `pOut` | Output buffer; matrix–vector forms write `num_of_rows` values. |
| `blockSize`, `block_size`, `num_block` | Elements per block and number of blocks. |
| `out_shift`, `oshift` | Output right shift for the selected fixed-point scale. |
| `layer`, `config` | Layer and configuration in higher-level forms. |

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L11084)
- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L11102)
- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L11107)
- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L11126)
- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L11127)
- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L11200)
- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L11296)
- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L11297)
- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L11324)
- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L11325)
- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L11326)
- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L11347)
- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L11348)
- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L11349)
- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L11350)
- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L11365)
- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L11366)
- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L11367)
- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L11368)
- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L11369)
- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L11370)
- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L11371)
- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L11372)
- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L11382)
- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L11383)
- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L11412)
- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L11413)
- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L11433)
- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L11455)
- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L11456)

<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-pointwise-3"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Array of `size` values; low-level activation modifies them in place. |
| `x`, `a`, `ann` | Scalar activation input or network for a genann activation callback. |
| `dec_bit`, `int_width` | Binary-point position: fractional or integer bit count of the fixed-point input. |
| `alpha`, `negative_slope`, `max`, `threshold` | Negative ReLU slope, upper limit and threshold. |
| `act`, `layer`, `tensor` | Activation object, layer or tensor to which it is applied. |

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L11083)
- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L11085)
- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L11100)
- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L11104)
- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L11105)
- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L11109)
- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L11112)
- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L11114)
- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L11115)
- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L11116)
- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L11117)
- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L11118)
- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L11119)
- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L11120)
- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L11121)
- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L11123)
- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L11124)
- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L11125)
- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L11172)
- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L11173)
- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L11174)
- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L11175)
- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L11176)
- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L11177)
- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L11181)
- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L11327)
- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L11328)
- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L11355)
- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L11356)
- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L11357)
- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L11358)
- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L11359)
- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L11360)
- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L11376)
- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L11377)
- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L11378)
- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L11379)
- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L11388)
- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L11389)

<a id="example-capi_44616543c9845426"></a>
#### Example: `ml\genann_act_linear`

The linear activation preserves 3.25 exactly.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\genann\prepared\genann_act_linear(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ann` | Borrowed pointer to a live genann fixture. The linear activation ignores this argument; no ownership is transferred. |
| `a` | `3.25` — Activation input. |

The example check expects: `3.25`.

[LMX example](../../docs/core_catalog/bindings/genann_genann.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/genann_genann.help.lmx#L69)


<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Input vector of `dim_vec` elements and equally sized softmax output. |
| `layer`, `config` | Normalization layer and its settings. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L11106)
- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L11380)
- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L11381)
- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L11451)
- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L11452)
- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L11453)


<a id="family-allocate-2"></a>
### Storage preparation and release

**Arguments:** `act`, `layer` — Activation object or layer whose allocated resources are released.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L11113)
- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L11122)


<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.


<a id="family-nn-pointwise-4"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `Im_in`, `Im_out` | Input/output image arrays; CHW/HWC in the name specifies axis order. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Input width, height and channels; output width/height. Each buffer holds the product of its dimensions. |
| `wt`, `ch_im_out`, `dim_kernel_x`, `dim_kernel_y` | Weight kernels, output channel count and kernel width/height. |
| `padding_x`, `padding_y`, `stride_x`, `stride_y`, `dilation_x`, `dilation_y` | Edge padding, window stride and kernel-element spacing along each axis. |
| `bias`, `bias_shift`, `out_shift` | Output-channel biases, their left shift and the result’s right shift. |
| `bufferA` | Workspace for the selected low-level algorithm. |

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L11086)
- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L11089)
- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L11090)
- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L11092)
- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L11095)
- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L11096)
- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L11097)
- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L11101)
- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L11108)
- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L11129)
- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11130)
- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L11145)
- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L11146)
- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L11148)
- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L11149)
- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L11165)
- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L11166)
- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11187)
- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11188)
- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11190)
- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L11310)
- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L11311)
- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11329)
- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11330)
- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11331)
- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11332)
- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11333)
- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11334)
- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11335)
- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11336)
- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11337)
- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11338)
- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11343)
- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11344)
- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11345)
- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L11346)
- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11361)
- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11362)
- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11363)
- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11364)
- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11384)
- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11385)
- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L11386)
- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L11387)
- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L11403)
- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11404)
- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L11458)
- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L11459)


<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `layer`, `in` | Existing layer or input node when constructing a convolution layer. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Filter count, kernel dimensions and input length. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Stride, edge padding and dilation along the relevant axes. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L11128)
- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/ml.lm2#L11131)
- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L11143)
- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L11147)
- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L11150)
- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L11151)
- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L11164)
- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L11189)
- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L11286)
- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L11287)
- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L11402)
- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L11457)


<a id="family-allocate-3"></a>
### Storage preparation and release

**Arguments:** `layer` — Convolution layer whose work storage is released.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L11144)


<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `cell`, `layer`, `config` | Recurrent cell/layer and configuration. |
| `in`, `h0`, `n1`, `rnn_flag` | Input node, initial hidden state, neuron count and recurrence mode. |
| `offset`, `par` | Offset and parameter array when constructing a layer from existing weights. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L11191)
- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L11192)
- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L11193)
- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L11194)
- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L11293)
- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L11294)
- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L11298)
- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L11299)
- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L11300)
- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L11312)
- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L11313) — Get an RNN ready for continuous feeding
- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L11398)
- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L11399)
- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L11400)
- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L11401)
- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L11439)
- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L11440)
- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L11441)
- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L11442)

<a id="purpose-model"></a>
## Model construction and execution


<a id="family-layer-2"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `m`, `network`, `layer`, `pre` | Model, layer and preceding layer/node. |
| `input`, `in`, `input_shape`, `output_shape` | Input data/node and input/output tensor shapes. |
| `output_unit`, `n1`, `w`, `b`, `par`, `offset` | Neuron count, weights, biases or a parameter block with its starting offset. |
| `p_buf` | Supplied storage for the model or its work data. |
| `prob` | Dropout probability. |

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L11087)
- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L11093)
- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L11098)
- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L11103)
- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L11133)
- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L11135)
- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L11156)
- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L11159)
- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L11161)
- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L11162)
- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L11170)
- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L11197)
- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L11198)
- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L11199)
- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L11289)
- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L11290)
- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L11291)
- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L11292)
- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L11295)
- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L11405)
- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L11408)
- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L11409)
- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L11410)
- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L11411)
- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L11414)
- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L11423)
- [`ml\output_build`](../../docs/core_catalog/bindings/ml.lm2#L11425)
- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L11426)
- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L11427)
- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L11428)
- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L11430)
- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L11431)
- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L11432)
- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L11434)
- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L11474)


<a id="family-nn-pointwise-5"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `ann`, `inputs` | genann network and an input array of length `ann.inputs`; `genann_run` returns the network’s internal output buffer. |
| `pV`, `pM`, `dim_vec`, `num_of_rows` | Vector of length `dim_vec` and weight matrix `num_of_rows × dim_vec`. |
| `bias`, `bias_shift`, `out_shift`, `pOut`, `vec_buffer` | Biases and fixed-point shifts, output of `num_of_rows` values and workspace. |
| `run`, `build`, `free`, `parameters` | Custom Lambda layer execution, setup and release callbacks, plus their data. |
| `top`, `bottom`, `left`, `right`, `h`, `w` | Border or spatial-axis sizes set by parameter constructors. |
| `output`, `expected_output` | Actual and expected scalar outputs for error computation. |

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L11099)
- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L11134)
- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L11137)
- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L11152)
- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L11157)
- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L11163)
- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L11184)
- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L11196)
- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L11201)
- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L11280)
- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L11281)
- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L11322)
- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L11351)
- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L11352)
- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L11353)
- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L11354)
- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L11444)
- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L11449)
- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L11454)
- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L11469)

<a id="example-capi_c55981e6d1e00d43"></a>
#### Example: `ml\compute_error`

Outputs 3 and 1 have half-squared error 2; matching outputs have error zero.

```lmx
Examples:
    usage:
        double: output 3.0
        double: expected_output 1.0
        return: double
        run:
            return: ml\compute_error(output := output; expected_output := expected_output)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_micro_mlp_afan_neural_network\Examples\usage\run(3.0, 1.0)
C99Help_micro_mlp_afan_neural_network\Examples\usage\run(0.5, 0.5)
```

Results in order: `2.0`, `0.0`.


The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `output` | `3.0` — Actual output. |
| `expected_output` | `1.0` — Desired output. |

The example check expects: `2.0`.

[LMX example](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L63)


<a id="family-allocate-4"></a>
### Storage preparation and release

**Arguments:** `m`, `layer`, `network`, `pre` — Model, layer or associated state to shut down and release.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L11160)
- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L11171)
- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L11406)
- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L11407)
- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L11429)


<a id="family-data-2"></a>
### Data and serialization

**Arguments:** `network`, `filename` — Network and filename; saving reads the network and loading creates it from the file.

- [`ml\load_network`](../../docs/core_catalog/bindings/ml.lm2#L11323)
- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L11443)


<a id="family-nn-shape-2"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `h`, `w`, `c` | Height, width and channels; tensor size is `h × w × c`. |
| `s` | Shape structure whose element count is computed. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L11445)
- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L11446)

<a id="example-capi_dc6db9b05e593795"></a>
#### Example: `ml\shape_size`

Calculate the scalar element count for height 2, width 3, channels 4.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\nnom\prepared\shape_size(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_s` | A live native nnom_3d_shape_t with h=2, w=3, c=4, created with shape(2,3,4) or the equivalent admitted native initializer. |

Conditions of this example:

- All dimensions are small enough that their product fits size_t.
- shape_size borrows the shape and does not allocate a tensor.

The example check expects: `24`.

[LMX example](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L63)


<a id="purpose-training"></a>
## Training and gradients

A forward pass evaluates the model, a loss function compares it with the target, and a backward pass obtains gradients. Parameter updates use the selected algorithm and its state.


<a id="family-train"></a>
### Loss evaluation and training

| Arguments | Meaning and use |
| --- | --- |
| `ann`, `network` | Network being trained; the call modifies its weights. |
| `inputs`, `desired_outputs`, `_x`, `_y`, `n`, `length` | Training inputs, target outputs and example count; each vector matches network input/output width. |
| `learning_rate`, `lr`, `mini_size` | Learning rate and mini-batch size. |
| `min_epoch`, `max_epoch`, `max_drop_streak`, `frac_val` | Epoch bounds, worsening limit for stopping and validation-set fraction. |
| `output`, `expected_output`, `loss_function` | Actual/expected output and selected loss function. |

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L11132)
- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L11138)
- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L11139)
- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L11185)
- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L11318)
- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L11319)
- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L11477)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Example: `ml\xttrain`

A 1-1-1 network with zero weights and biases predicts 0.5; target 0.5 has zero error.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\tinn\prepared\xttrain(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | By-value Tinn for nips=1,nhid=1,nops=1,nb=2,nw=2; live float buffers w=[0,0], x=w+1, b=[0,0], h=[0],o=[0]. The fixture admits the real pointer-containing struct layout. |
| `in` | Readable one-element float array [0]. |
| `tg` | Readable one-element float array [0.5]. |
| `rate` | `0.0` — Use zero learning rate so this check does not update weights. |

Conditions of this example:

- Initialize the fixture deterministically; xtbuild randomizes weights and biases, so an unmodified random network does not satisfy this test.
- By-value Tinn copies do not clone its backing arrays; retain and release their ownership once.

The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L62) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L83)


<a id="family-graph"></a>
### Building a computation graph

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `w` | Input graph nodes, including operands and weights. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Operand/axis counts and dimensions, graph node/root counts or batch size, according to the constructor. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Strides, window sizes and boundary padding for spatial operations. |
| `v` | Leaf-node data array; its size follows the specified shape. |
| `fp` | Graph-serialization stream. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L11202)
- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L11203)
- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L11204)
- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L11205)
- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L11206)
- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L11207)
- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L11208)
- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L11209)
- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L11210)
- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L11211)
- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L11212)
- [`ml\kad_compile`](../../docs/core_catalog/bindings/ml.lm2#L11213)
- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L11214) — Compile/linearize a computational graph
- [`ml\kad_const`](../../docs/core_catalog/bindings/ml.lm2#L11217)
- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L11218)
- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L11219)
- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L11220)
- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L11221)
- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L11222)
- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L11223)
- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L11224) — Compute the value at a node
- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L11225)
- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L11226)
- [`ml\kad_feed`](../../docs/core_catalog/bindings/ml.lm2#L11227)
- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L11228)
- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L11229)
- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L11230)
- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L11231)
- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L11234)
- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L11235)
- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L11236)
- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L11237)
- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L11238)
- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L11239)
- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L11240)
- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L11243)
- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L11245)
- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L11246)
- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L11247)
- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L11248)
- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L11249)
- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L11250)
- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L11251)
- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L11252)
- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L11253)
- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L11254)
- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L11257)
- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L11258)
- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L11259)
- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L11260)
- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L11261)
- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L11262)
- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L11263)
- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L11264)
- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L11265)
- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L11266) — Unroll a recurrent computation graph
- [`ml\kad_var`](../../docs/core_catalog/bindings/ml.lm2#L11267)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Example: `ml\kad_len`

Count 6 elements in a node with shape [2,3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\kann\prepared\kad_len(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `p` | Live kad_node_t with n_d=2 and d[0]=2,d[1]=3, created through the admitted node API or a validated native fixture. |

The example check expects: `6`.

[LMX example](../../docs/core_catalog/bindings/kann_kann.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/kann_kann.help.lmx#L65)


<a id="family-nn-shape-3"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `x`, `p` | Input node or array of nodes to concatenate. |
| `axis`, `start`, `end` | Selected axis and slice bounds. |
| `n`, `n_d`, `d` | Node/axis count and array of new shape dimensions. |

- [`ml\kad_concat`](../../docs/core_catalog/bindings/ml.lm2#L11215)
- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L11216)
- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L11244)
- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L11255)


<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `x`, `y` — Two matrix nodes; inner product dimensions must agree, and the result is a new graph node.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L11232)


<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `axis` | Input node and axis for summation or averaging. |
| `n` | For `kad_max`, number of nodes in array `x` over which the maximum is taken. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L11233)
- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L11241)
- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L11242)


<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `x` — Input softmax node; normalization uses the last dimension of its shape.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L11256)


<a id="family-nn-pointwise-6"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Network, cost-node label and whether to compute gradients as well. |
| `x`, `y`, `n` | Input/target arrays containing n examples for network cost evaluation. |
| `g`, `thres` | Array of n gradients and the norm-clipping threshold. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L11274) — Compute the cost and optionally gradients
- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L11275)
- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L11285)


<a id="family-layer-3"></a>
### Layers and model execution

**Arguments:** `t`, `n_out`, `cost_type` — Output-layer input node, output width and loss-function type.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L11288)


<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `ann`, `config` | Network/configuration for settings and property queries. |
| `ext_flag`, `ext_label` | Role flags and external-node label for locating graph inputs/outputs. |
| `src`, `des`, `size`, `base` | Copy source/destination and size; `base` is the storage region base. |
| `n_threads`, `max_batch_size` | Execution thread count and maximum batch size. |
| `h0`, `h`, `decay`, `g` | Previous state/accumulator, decay coefficient and gradients in training helpers. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L11110)
- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L11182)
- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L11268)
- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L11269)
- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L11270)
- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L11271)
- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L11283) — Get the size of a feed node, assuming mini-batch size 1
- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L11284)
- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L11303) — Enable/disable multi-threading (requiring pthread)
- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L11316)
- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L11317) — Switch between training and prediction networks (effective only when there are switch nodes)
- [`ml\kann_unroll`](../../docs/core_catalog/bindings/ml.lm2#L11320)
- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L11321)
- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L11373)
- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L11374)
- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L11375)
- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L11416)
- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L11418)
- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L11419)
- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L11424)
- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L11447)
- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L11450)
- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L11468)
- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L11470)
- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L11471)
- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L11475)

[All operator groups](../operators.en.md)
