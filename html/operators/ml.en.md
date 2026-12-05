# Machine learning

Machine learning — the Genann, KANN, Neural Network (afan0918), NNoM and Tinn libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml`.

Working with a model involves preparing data and network structure, running a forward calculation, and, for training, computing loss and updating parameters. Tensor shapes, value types and intermediate storage follow the particular model.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Genann | [Help](../../docs/core_catalog/bindings/genann_genann.help.lmx) | [Adapters](../../docs/core_catalog/bindings/genann_genann.lm3) | genann implements small fully connected neural networks with selectable activation callbacks. |
| KANN | [Help](../../docs/core_catalog/bindings/kann_kann.help.lmx) | [Adapters](../../docs/core_catalog/bindings/kann_kann.lm3) | Build computational graphs for neural networks and automatic differentiation with explicit node dimensions. |
| Neural Network (afan0918) | [Help](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) | [Adapters](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3) | Build and train dense neural networks; the scalar error helper computes half the squared output difference. |
| Tinn | [Help](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3) | Train a one-hidden-layer neural network whose Tinn struct contains pointers to mutable weights and activation buffers. |
| NNoM | [Help](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/nnom_nnom.lm3) | Small neural-network inference for embedded systems. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `genann_act_linear` with a `BridgeData\CallResult` result](../../docs/core_catalog/signatures/examples/usage.lm3#L13)
- [Binding `LinearActivation\apply` to the `genann_actfun` signature](../../docs/core_catalog/signatures/examples/usage.lm3#L35)
- [Creating a callback adapter for `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm3#L58)

### Calling a linear activation

Supply a prepared context and `ann` pointer. A named signature binds the arguments to the adapter method, which returns `BridgeData\CallResult`. Linear activation preserves its input: `3.25` produces `3.25`.

```lmx
TypedSignatureExample:
    @: context
    @BridgeAbi\Pointer: ann
    double: value
    required: context ann value
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear @C99Typed_capi_44616543c9845426\invoke
        return: linear(context := context, arg_ann := ann, arg_a := value)
```

### An LMX method with a callback signature

`LinearActivation\apply` is an ordinary LMX method that returns its numeric argument. `CallbackSignatureExample` binds it to `genann_actfun` and calls it through that name.

```lmx
LinearActivation:
    @BridgeAbi\Pointer: arg_ann
    double: arg_a
    required: arg_ann arg_a
    return: double
    apply:
        return: arg_a

CallbackSignatureExample:
    @BridgeAbi\Pointer: ann
    double: value
    required: ann value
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
    required: nativeSignature context owner lifetime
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

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2837)
- [`ml\genann_copy`](../../docs/core_catalog/bindings/genann_genann.lm3#L222)
- [`ml\genann_init`](../../docs/core_catalog/bindings/genann_genann.lm3#L246)
- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3304)
- [`ml\kann_clone`](../../docs/core_catalog/bindings/kann_kann.lm3#L2013)
- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/kann_kann.lm3#L2026) — Copy internal values back to a node
- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/kann_kann.lm3#L2143) — Bind float arrays to feed nodes
- [`ml\kann_new`](../../docs/core_catalog/bindings/kann_kann.lm3#L2455) — Generate a network from a computational graph
- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/kann_kann.lm3#L2469)
- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/kann_kann.lm3#L2481)
- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2496)
- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/kann_kann.lm3#L2513)
- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/kann_kann.lm3#L2526)
- [`ml\new_tensor`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5127)
- [`ml\nnom_mem`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5202)
- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2197)
- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5659)
- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5672)
- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5685)
- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5697)
- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5710)
- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5727)
- [`ml\tensor_size`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5744)
- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5756)


<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Tensor, network, data set or RNN cell whose resources are released. |
| `p`, `size` | Block to free or new allocation size in bytes. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3063)
- [`ml\genann_free`](../../docs/core_catalog/bindings/genann_genann.lm3#L234)
- [`ml\kann_data_free`](../../docs/core_catalog/bindings/kann_kann.lm3#L2069)
- [`ml\kann_delete`](../../docs/core_catalog/bindings/kann_kann.lm3#L2093)
- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/kann_kann.lm3#L2105)
- [`ml\nnom_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5154)
- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5190)
- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5514)
- [`ml\xtfree`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L86)


<a id="family-data"></a>
### Data and serialization

| Arguments | Meaning and use |
| --- | --- |
| `ann` | Network to save; loading returns a newly created network. |
| `fn`, `path`, `fp`, `in`, `out` | Filename or open stream for reading/writing a model or data. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/genann_genann.lm3#L285)
- [`ml\genann_write`](../../docs/core_catalog/bindings/genann_genann.lm3#L325)
- [`ml\kann_data_read`](../../docs/core_catalog/bindings/kann_kann.lm3#L2081)
- [`ml\kann_load`](../../docs/core_catalog/bindings/kann_kann.lm3#L2417)
- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/kann_kann.lm3#L2429)
- [`ml\kann_save`](../../docs/core_catalog/bindings/kann_kann.lm3#L2592)
- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/kann_kann.lm3#L2605)
- [`ml\xtload`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L98)
- [`ml\xtsave`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L136)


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

- [`ml\Concat`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2268)
- [`ml\Cropping`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2316)
- [`ml\Flatten`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2360)
- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2567)
- [`ml\concat_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2851)
- [`ml\concat_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2863)
- [`ml\concat_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2875)
- [`ml\cropping_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3003)
- [`ml\cropping_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3015)
- [`ml\cropping_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3027)
- [`ml\flatten_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3172)
- [`ml\flatten_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3184)
- [`ml\flatten_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3196)
- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3777)
- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3799)
- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3821)
- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3843)
- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4832)
- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4854)
- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4876)
- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4898)
- [`ml\reshape_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5367)
- [`ml\reshape_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5379)
- [`ml\reshape_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5391)
- [`ml\reshape_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5403)
- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5804)
- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5816)
- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5828)


<a id="family-nn-pointwise-2"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `Im_in`, `Im_out` | Input/output image arrays; CHW/HWC in the name specifies axis order. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Input width, height and channels; output width/height. Each buffer holds the product of its dimensions. |
| `dim_kernel_x`, `dim_kernel_y` | Replication factors along width and height for upsampling. |
| `bufferA` | Low-level operation work storage, sized for the selected q7/q15 form and image shape. |

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4748)
- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4769)
- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4790)
- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4811)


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

- [`ml\Add`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2217)
- [`ml\Mult`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2458)
- [`ml\Sub`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2517)
- [`ml\add_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2726)
- [`ml\add_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2738)
- [`ml\io_add_aux`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3354)
- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/kann_kann.lm3#L2347)
- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2359)
- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3392)
- [`ml\local_add_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3407)
- [`ml\local_add_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3423)
- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4001)
- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4018)
- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4035)
- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4052)
- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4333)
- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4349)
- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4365)
- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4381)
- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4397)
- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4413)
- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4429)
- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4445)
- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4586)
- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4602)
- [`ml\mult_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5091)
- [`ml\mult_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5103)
- [`ml\prediction_summary`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5343)
- [`ml\sub_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5599)
- [`ml\sub_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5611)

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

- [`ml\Activation`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2205)
- [`ml\AdvReLU`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2229)
- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2432)
- [`ml\ReLU`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2483)
- [`ml\Sigmoid`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2494)
- [`ml\TanH`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2543)
- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2579)
- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2605)
- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2618)
- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2630)
- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2642)
- [`ml\act_relu`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2654)
- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2665)
- [`ml\act_tanh`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2677)
- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2689)
- [`ml\activation_function`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L120)
- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L133)
- [`ml\activation_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2714)
- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/genann_genann.lm3#L144)
- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/genann_genann.lm3#L157)
- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/genann_genann.lm3#L170)
- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/genann_genann.lm3#L183)
- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/genann_genann.lm3#L196)
- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/genann_genann.lm3#L209)
- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/genann_genann.lm3#L261)
- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3439)
- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3455)
- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4149)
- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4163)
- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4177)
- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4191)
- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4205)
- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4219)
- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4504)
- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4517)
- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4530)
- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4544)
- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4720)
- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4734)

<a id="example-capi_44616543c9845426"></a>
#### Example: `ml\genann_act_linear`

The linear activation preserves 3.25 exactly.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_genann_genann\capi_44616543c9845426(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ann` | Borrowed pointer to a live genann fixture. The linear activation ignores this argument; no ownership is transferred. |
| `a` | `3.25` — Activation input. |

The example check expects: `3.25`.

[LMX example](../../docs/core_catalog/bindings/genann_genann.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/genann_genann.help.lmx#L68)


<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Input vector of `dim_vec` elements and equally sized softmax output. |
| `layer`, `config` | Normalization layer and its settings. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2506)
- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4558)
- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4572)
- [`ml\softmax_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5550)
- [`ml\softmax_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5562)
- [`ml\softmax_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5574)


<a id="family-allocate-2"></a>
### Storage preparation and release

**Arguments:** `act`, `layer` — Activation object or layer whose allocated resources are released.

- [`ml\act_delete`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2593)
- [`ml\activation_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2702)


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

- [`ml\AvgPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2243)
- [`ml\Conv2D`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2280)
- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2298)
- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2328)
- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2371)
- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2382)
- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2393)
- [`ml\MaxPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2444)
- [`ml\SumPool`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2529)
- [`ml\avgpool_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2762)
- [`ml\avgpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2774)
- [`ml\conv2d_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2911)
- [`ml\conv2d_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2923)
- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2947)
- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2959)
- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3148)
- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3160)
- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3208)
- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3220)
- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3244)
- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/kann_kann.lm3#L2539)
- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/kann_kann.lm3#L2553)
- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3471)
- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3497)
- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3523)
- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3549)
- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3575)
- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3608)
- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3641)
- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3675)
- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3709)
- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3743)
- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3865)
- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3899)
- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3933)
- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3967)
- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4233)
- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4258)
- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4283)
- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4308)
- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4618)
- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4644)
- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4670)
- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4695)
- [`ml\maxpool_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4980)
- [`ml\maxpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4992)
- [`ml\sumpool_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5635)
- [`ml\sumpool_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5647)


<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `layer`, `in` | Existing layer or input node when constructing a convolution layer. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Filter count, kernel dimensions and input length. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Stride, edge padding and dilation along the relevant axes. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2750)
- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2786)
- [`ml\conv2d_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2887)
- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2935)
- [`ml\conv_output_length`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2971)
- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2987)
- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3136)
- [`ml\global_pool_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3232)
- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/kann_kann.lm3#L2200)
- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/kann_kann.lm3#L2216)
- [`ml\maxpool_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4968)
- [`ml\sumpool_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5623)


<a id="family-allocate-3"></a>
### Storage preparation and release

**Arguments:** `layer` — Convolution layer whose work storage is released.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2899)


<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `cell`, `layer`, `config` | Recurrent cell/layer and configuration. |
| `in`, `h0`, `n1`, `rnn_flag` | Input node, initial hidden state, neuron count and recurrence mode. |
| `offset`, `par` | Offset and parameter array when constructing a layer from existing weights. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3256)
- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3268)
- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3280)
- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3292)
- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/kann_kann.lm3#L2305)
- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2319)
- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/kann_kann.lm3#L2373)
- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/kann_kann.lm3#L2387)
- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2401)
- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/kann_kann.lm3#L2568)
- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/kann_kann.lm3#L2580) — Get an RNN ready for continuous feeding
- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4920)
- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4932)
- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4944)
- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4956)
- [`ml\rnn_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5415)
- [`ml\rnn_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5427)
- [`ml\rnn_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5439)
- [`ml\rnn_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5451)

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

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2257)
- [`ml\Dense`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2346)
- [`ml\Input`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2404)
- [`ml\Output`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2470)
- [`ml\baselayer_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2798)
- [`ml\check_model_version`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2825)
- [`ml\default_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3039)
- [`ml\dense_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3075)
- [`ml\dense_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3099)
- [`ml\dense_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3111)
- [`ml\forward_propagation`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L204)
- [`ml\input_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3318)
- [`ml\input_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3330)
- [`ml\input_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3342)
- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/kann_kann.lm3#L2249)
- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2262)
- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/kann_kann.lm3#L2277)
- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/kann_kann.lm3#L2290)
- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/kann_kann.lm3#L2335)
- [`ml\model_compile`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5004)
- [`ml\model_io_format`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5042)
- [`ml\model_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5054)
- [`ml\model_set_callback`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5066)
- [`ml\model_stat`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5079)
- [`ml\new_model`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5115)
- [`ml\nnom_predict`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5214)
- [`ml\output_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5241)
- [`ml\output_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5253)
- [`ml\output_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5265)
- [`ml\prediction_create`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5277)
- [`ml\prediction_end`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5304)
- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5316)
- [`ml\prediction_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5328)
- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5355)
- [`ml\xtpredict`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L110)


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

- [`ml\Lambda`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2417)
- [`ml\border`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2810)
- [`ml\compute_error`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L109)
- [`ml\create_network`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L189)
- [`ml\default_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3051)
- [`ml\dilation`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3123)
- [`ml\genann_run`](../../docs/core_catalog/bindings/genann_genann.lm3#L297)
- [`ml\initialize_weights`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L229)
- [`ml\io_init`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3366)
- [`ml\kann_eval`](../../docs/core_catalog/bindings/kann_kann.lm3#L2117)
- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/kann_kann.lm3#L2131)
- [`ml\kernel`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3379)
- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4069)
- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4089)
- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4109)
- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4129)
- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5464)
- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5526)
- [`ml\stride`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5586)
- [`ml\upsample_run`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5780)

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
            return: C99Direct_capi_c55981e6d1e00d43\invoke(output := output; expected_output := expected_output)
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

[LMX example](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L61)


<a id="family-allocate-4"></a>
### Storage preparation and release

**Arguments:** `m`, `layer`, `network`, `pre` — Model, layer or associated state to shut down and release.

- [`ml\dense_free`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L3087)
- [`ml\free_network`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L217)
- [`ml\model_delete`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5018)
- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5030)
- [`ml\prediction_delete`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5292)


<a id="family-data-2"></a>
### Data and serialization

**Arguments:** `network`, `filename` — Network and filename; saving reads the network and loading creates it from the file.

- [`ml\load_network`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L243)
- [`ml\save_network`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L255)


<a id="family-nn-shape-2"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `h`, `w`, `c` | Height, width and channels; tensor size is `h × w × c`. |
| `s` | Shape structure whose element count is computed. |

- [`ml\shape`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5476)
- [`ml\shape_size`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5490)

<a id="example-capi_dc6db9b05e593795"></a>
#### Example: `ml\shape_size`

Calculate the scalar element count for height 2, width 3, channels 4.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_nnom_nnom\capi_dc6db9b05e593795(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_s` | A live native nnom_3d_shape_t with h=2, w=3, c=4, created with shape(2,3,4) or the equivalent admitted native initializer. |

Conditions of this example:

- All dimensions are small enough that their product fits size_t.
- shape_size borrows the shape and does not allocate a tensor.

The example check expects: `24`.

[LMX example](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L62)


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

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L146)
- [`ml\compute_loss`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L160)
- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3#L175)
- [`ml\genann_train`](../../docs/core_catalog/bindings/genann_genann.lm3#L310)
- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/kann_kann.lm3#L2644)
- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/kann_kann.lm3#L2664)
- [`ml\xttrain`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L149)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Example: `ml\xttrain`

A 1-1-1 network with zero weights and biases predicts 0.5; target 0.5 has zero error.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_micro_mlp_tinn\capi_4fb2d4d5251fa733(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L60) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L82)


<a id="family-graph"></a>
### Building a computation graph

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `w` | Input graph nodes, including operands and weights. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Operand/axis counts and dimensions, graph node/root counts or batch size, according to the constructor. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Strides, window sizes and boundary padding for spatial operations. |
| `v` | Leaf-node data array; its size follows the specified shape. |
| `fp` | Graph-serialization stream. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/kann_kann.lm3#L1088)
- [`ml\kad_add`](../../docs/core_catalog/bindings/kann_kann.lm3#L1100)
- [`ml\kad_avg`](../../docs/core_catalog/bindings/kann_kann.lm3#L1113)
- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/kann_kann.lm3#L1126)
- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/kann_kann.lm3#L1141)
- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/kann_kann.lm3#L1154)
- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/kann_kann.lm3#L1167)
- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/kann_kann.lm3#L1180)
- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/kann_kann.lm3#L1194)
- [`ml\kad_clone`](../../docs/core_catalog/bindings/kann_kann.lm3#L1208)
- [`ml\kad_cmul`](../../docs/core_catalog/bindings/kann_kann.lm3#L1222)
- [`ml\kad_compile`](../../docs/core_catalog/bindings/kann_kann.lm3#L1235)
- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/kann_kann.lm3#L1249) — Compile/linearize a computational graph
- [`ml\kad_const`](../../docs/core_catalog/bindings/kann_kann.lm3#L1291)
- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/kann_kann.lm3#L1305)
- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/kann_kann.lm3#L1320)
- [`ml\kad_delete`](../../docs/core_catalog/bindings/kann_kann.lm3#L1337)
- [`ml\kad_drand`](../../docs/core_catalog/bindings/kann_kann.lm3#L1350)
- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/kann_kann.lm3#L1362)
- [`ml\kad_dropout`](../../docs/core_catalog/bindings/kann_kann.lm3#L1374)
- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/kann_kann.lm3#L1387) — Compute the value at a node
- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/kann_kann.lm3#L1401)
- [`ml\kad_exp`](../../docs/core_catalog/bindings/kann_kann.lm3#L1414)
- [`ml\kad_feed`](../../docs/core_catalog/bindings/kann_kann.lm3#L1426)
- [`ml\kad_grad`](../../docs/core_catalog/bindings/kann_kann.lm3#L1439)
- [`ml\kad_len`](../../docs/core_catalog/bindings/kann_kann.lm3#L1453)
- [`ml\kad_load`](../../docs/core_catalog/bindings/kann_kann.lm3#L1465)
- [`ml\kad_log`](../../docs/core_catalog/bindings/kann_kann.lm3#L1478)
- [`ml\kad_max1d`](../../docs/core_catalog/bindings/kann_kann.lm3#L1516)
- [`ml\kad_max2d`](../../docs/core_catalog/bindings/kann_kann.lm3#L1531)
- [`ml\kad_mse`](../../docs/core_catalog/bindings/kann_kann.lm3#L1549)
- [`ml\kad_mul`](../../docs/core_catalog/bindings/kann_kann.lm3#L1562)
- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/kann_kann.lm3#L1575)
- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/kann_kann.lm3#L1588)
- [`ml\kad_rand`](../../docs/core_catalog/bindings/kann_kann.lm3#L1602)
- [`ml\kad_relu`](../../docs/core_catalog/bindings/kann_kann.lm3#L1640)
- [`ml\kad_reverse`](../../docs/core_catalog/bindings/kann_kann.lm3#L1666)
- [`ml\kad_rng`](../../docs/core_catalog/bindings/kann_kann.lm3#L1679)
- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/kann_kann.lm3#L1690)
- [`ml\kad_save`](../../docs/core_catalog/bindings/kann_kann.lm3#L1702)
- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/kann_kann.lm3#L1716)
- [`ml\kad_select`](../../docs/core_catalog/bindings/kann_kann.lm3#L1731)
- [`ml\kad_sigm`](../../docs/core_catalog/bindings/kann_kann.lm3#L1745)
- [`ml\kad_sin`](../../docs/core_catalog/bindings/kann_kann.lm3#L1757)
- [`ml\kad_size_const`](../../docs/core_catalog/bindings/kann_kann.lm3#L1769)
- [`ml\kad_size_var`](../../docs/core_catalog/bindings/kann_kann.lm3#L1782)
- [`ml\kad_square`](../../docs/core_catalog/bindings/kann_kann.lm3#L1822)
- [`ml\kad_srand`](../../docs/core_catalog/bindings/kann_kann.lm3#L1834)
- [`ml\kad_stack`](../../docs/core_catalog/bindings/kann_kann.lm3#L1847)
- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/kann_kann.lm3#L1860)
- [`ml\kad_sub`](../../docs/core_catalog/bindings/kann_kann.lm3#L1872)
- [`ml\kad_switch`](../../docs/core_catalog/bindings/kann_kann.lm3#L1885)
- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/kann_kann.lm3#L1898)
- [`ml\kad_tanh`](../../docs/core_catalog/bindings/kann_kann.lm3#L1912)
- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/kann_kann.lm3#L1081)
- [`ml\kad_unroll`](../../docs/core_catalog/bindings/kann_kann.lm3#L1924) — Unroll a recurrent computation graph
- [`ml\kad_var`](../../docs/core_catalog/bindings/kann_kann.lm3#L1939)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Example: `ml\kad_len`

Count 6 elements in a node with shape [2,3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_kann_kann\capi_7ad113e4ebee4519(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `p` | Live kad_node_t with n_d=2 and d[0]=2,d[1]=3, created through the admitted node API or a validated native fixture. |

The example check expects: `6`.

[LMX example](../../docs/core_catalog/bindings/kann_kann.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/kann_kann.help.lmx#L64)


<a id="family-nn-shape-3"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `x`, `p` | Input node or array of nodes to concatenate. |
| `axis`, `start`, `end` | Selected axis and slice bounds. |
| `n`, `n_d`, `d` | Node/axis count and array of new shape dimensions. |

- [`ml\kad_concat`](../../docs/core_catalog/bindings/kann_kann.lm3#L1263)
- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/kann_kann.lm3#L1277)
- [`ml\kad_reshape`](../../docs/core_catalog/bindings/kann_kann.lm3#L1652)
- [`ml\kad_slice`](../../docs/core_catalog/bindings/kann_kann.lm3#L1795)


<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `x`, `y` — Two matrix nodes; inner product dimensions must agree, and the result is a new graph node.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/kann_kann.lm3#L1490)


<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `axis` | Input node and axis for summation or averaging. |
| `n` | For `kad_max`, number of nodes in array `x` over which the maximum is taken. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/kann_kann.lm3#L1503)
- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/kann_kann.lm3#L1614)
- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/kann_kann.lm3#L1627)


<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `x` — Input softmax node; normalization uses the last dimension of its shape.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/kann_kann.lm3#L1810)


<a id="family-nn-pointwise-6"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Network, cost-node label and whether to compute gradients as well. |
| `x`, `y`, `n` | Input/target arrays containing n examples for network cost evaluation. |
| `g`, `thres` | Array of n gradients and the norm-clipping threshold. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/kann_kann.lm3#L2040) — Compute the cost and optionally gradients
- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/kann_kann.lm3#L2054)
- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/kann_kann.lm3#L2186)


<a id="family-layer-3"></a>
### Layers and model execution

**Arguments:** `t`, `n_out`, `cost_type` — Output-layer input node, output width and loss-function type.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/kann_kann.lm3#L2235)


<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `ann`, `config` | Network/configuration for settings and property queries. |
| `ext_flag`, `ext_label` | Role flags and external-node label for locating graph inputs/outputs. |
| `src`, `des`, `size`, `base` | Copy source/destination and size; `base` is the storage region base. |
| `n_threads`, `max_batch_size` | Execution thread count and maximum batch size. |
| `h0`, `h`, `decay`, `g` | Previous state/accumulator, decay coefficient and gradients in training helpers. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L2555)
- [`ml\genann_randomize`](../../docs/core_catalog/bindings/genann_genann.lm3#L273)
- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/kann_kann.lm3#L1954)
- [`ml\kann_apply1`](../../docs/core_catalog/bindings/kann_kann.lm3#L1972)
- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/kann_kann.lm3#L1985)
- [`ml\kann_class_error`](../../docs/core_catalog/bindings/kann_kann.lm3#L2000)
- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/kann_kann.lm3#L2158) — Get the size of a feed node, assuming mini-batch size 1
- [`ml\kann_find`](../../docs/core_catalog/bindings/kann_kann.lm3#L2172)
- [`ml\kann_mt`](../../docs/core_catalog/bindings/kann_kann.lm3#L2441) — Enable/disable multi-threading (requiring pthread)
- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/kann_kann.lm3#L2618)
- [`ml\kann_switch`](../../docs/core_catalog/bindings/kann_kann.lm3#L2631) — Switch between training and prediction networks (effective only when there are switch nodes)
- [`ml\kann_unroll`](../../docs/core_catalog/bindings/kann_kann.lm3#L2685)
- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/kann_kann.lm3#L2698)
- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4461)
- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4476)
- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L4490)
- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5141)
- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5166)
- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5178)
- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5228)
- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5502)
- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5538)
- [`ml\upsample_build`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5768)
- [`ml\upsample_s`](../../docs/core_catalog/bindings/nnom_nnom.lm3#L5792)
- [`ml\xtbuild`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L72)
- [`ml\xtprint`](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3#L123)

[All operator groups](../operators.en.md)
