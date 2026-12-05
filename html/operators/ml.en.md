# Machine learning

Machine learning — the Genann, KANN, Neural Network (afan0918), NNoM and Tinn libraries.

[All operator groups](../operators.en.md)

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

- `ml\chw2hwc_q7`
- `ml\genann_copy`
- `ml\genann_init`
- `ml\hwc2chw_q7`
- `ml\kann_clone`
- `ml\kann_copy_mt` — Copy internal values back to a node
- `ml\kann_feed_bind` — Bind float arrays to feed nodes
- `ml\kann_new` — Generate a network from a computational graph
- `ml\kann_new_bias`
- `ml\kann_new_leaf`
- `ml\kann_new_leaf2`
- `ml\kann_new_scalar`
- `ml\kann_new_weight`
- `ml\new_tensor`
- `ml\nnom_mem`
- `ml\nnom_mem_stat`
- `ml\tensor_chw2hwc_q7`
- `ml\tensor_cpy_attr`
- `ml\tensor_get_num_channel`
- `ml\tensor_hwc2chw_q7`
- `ml\tensor_set_attr`
- `ml\tensor_set_attr_v`
- `ml\tensor_size`
- `ml\tensor_size_byte`


<a id="family-allocate"></a>
### Storage preparation and release

- `ml\delete_tensor`
- `ml\genann_free`
- `ml\kann_data_free`
- `ml\kann_delete`
- `ml\kann_delete_unrolled`
- `ml\nnom_free`
- `ml\nnom_malloc`
- `ml\simple_cell_free`
- `ml\xtfree`


<a id="family-data"></a>
### Data and serialization

- `ml\genann_read`
- `ml\genann_write`
- `ml\kann_data_read`
- `ml\kann_load`
- `ml\kann_load_fp`
- `ml\kann_save`
- `ml\kann_save_fp`
- `ml\xtload`
- `ml\xtsave`


<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.


<a id="family-nn-shape"></a>
### Shape transformations

- `ml\Concat`
- `ml\Cropping`
- `ml\Flatten`
- `ml\ZeroPadding`
- `ml\concat_build`
- `ml\concat_run`
- `ml\concat_s`
- `ml\cropping_build`
- `ml\cropping_run`
- `ml\cropping_s`
- `ml\flatten_build`
- `ml\flatten_run`
- `ml\flatten_s`
- `ml\local_cropping_CHW_q15`
- `ml\local_cropping_CHW_q7`
- `ml\local_cropping_HWC_q15`
- `ml\local_cropping_HWC_q7`
- `ml\local_zero_padding_CHW_q15`
- `ml\local_zero_padding_CHW_q7`
- `ml\local_zero_padding_HWC_q15`
- `ml\local_zero_padding_HWC_q7`
- `ml\reshape_build`
- `ml\reshape_free`
- `ml\reshape_run`
- `ml\reshape_s`
- `ml\zero_padding_build`
- `ml\zero_padding_run`
- `ml\zeropadding_s`


<a id="family-nn-pointwise-2"></a>
### Element-wise operations

- `ml\local_up_sampling_q15_CHW`
- `ml\local_up_sampling_q15_HWC`
- `ml\local_up_sampling_q7_CHW`
- `ml\local_up_sampling_q7_HWC`


<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.

- `ml\Add`
- `ml\Mult`
- `ml\Sub`
- `ml\add_run`
- `ml\add_s`
- `ml\io_add_aux`
- `ml\kann_layer_layernorm`
- `ml\kann_layer_layernorm2`
- `ml\local_1_minor_z_q15`
- `ml\local_add_q15`
- `ml\local_add_q7`
- `ml\local_dot_q15`
- `ml\local_dot_q15_opt`
- `ml\local_dot_q7`
- `ml\local_dot_q7_opt`
- `ml\local_mult_q15`
- `ml\local_mult_q7`
- `ml\local_multiple_add_q15`
- `ml\local_multiple_add_q7`
- `ml\local_multiple_mult_q15`
- `ml\local_multiple_mult_q7`
- `ml\local_multiple_sub_q15`
- `ml\local_multiple_sub_q7`
- `ml\local_sub_q15`
- `ml\local_sub_q7`
- `ml\mult_run`
- `ml\mult_s`
- `ml\prediction_summary`
- `ml\sub_run`
- `ml\sub_s`

<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-pointwise-3"></a>
### Element-wise operations

- `ml\Activation`
- `ml\AdvReLU`
- `ml\LeakyReLU`
- `ml\ReLU`
- `ml\Sigmoid`
- `ml\TanH`
- `ml\act_adv_relu`
- `ml\act_get_dec_bit`
- `ml\act_hard_sigmoid`
- `ml\act_hard_tanh`
- `ml\act_leaky_relu`
- `ml\act_relu`
- `ml\act_sigmoid`
- `ml\act_tanh`
- `ml\act_tensor_run`
- `ml\activation_function`
- `ml\activation_function_derivative`
- `ml\activation_run`
- `ml\genann_act_linear`
- `ml\genann_act_relu`
- `ml\genann_act_sigmoid`
- `ml\genann_act_sigmoid_cached`
- `ml\genann_act_tanh`
- `ml\genann_act_threshold`
- `ml\genann_init_sigmoid_lookup`
- `ml\local_adv_relu_q15`
- `ml\local_adv_relu_q7`
- `ml\local_hard_sigmoid_q15`
- `ml\local_hard_sigmoid_q7`
- `ml\local_hard_tanh_q15`
- `ml\local_hard_tanh_q7`
- `ml\local_leaky_relu_q15`
- `ml\local_leaky_relu_q7`
- `ml\local_relu_q15`
- `ml\local_relu_q7`
- `ml\local_sigmoid_q15`
- `ml\local_sigmoid_q7`
- `ml\local_tanh_q15`
- `ml\local_tanh_q7`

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

- `ml\Softmax`
- `ml\local_softmax_q15`
- `ml\local_softmax_q7`
- `ml\softmax_build`
- `ml\softmax_run`
- `ml\softmax_s`


<a id="family-allocate-2"></a>
### Storage preparation and release

- `ml\act_delete`
- `ml\activation_free`


<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.


<a id="family-nn-pointwise-4"></a>
### Element-wise operations

- `ml\AvgPool`
- `ml\Conv2D`
- `ml\Conv2DTrans`
- `ml\DW_Conv2D`
- `ml\GlobalAvgPool`
- `ml\GlobalMaxPool`
- `ml\GlobalSumPool`
- `ml\MaxPool`
- `ml\SumPool`
- `ml\avgpool_run`
- `ml\avgpool_s`
- `ml\conv2d_run`
- `ml\conv2d_s`
- `ml\conv2d_trans_run`
- `ml\conv2d_trans_s`
- `ml\dw_conv2d_run`
- `ml\dw_conv2d_s`
- `ml\global_avgpool_s`
- `ml\global_maxpool_s`
- `ml\global_sumpool_s`
- `ml\kann_new_weight_conv1d`
- `ml\kann_new_weight_conv2d`
- `ml\local_avepool_q15_CHW`
- `ml\local_avepool_q15_HWC`
- `ml\local_avepool_q7_CHW`
- `ml\local_avepool_q7_HWC`
- `ml\local_conv_trans_HWC_q15_nonsquare`
- `ml\local_conv_trans_HWC_q7_nonsquare`
- `ml\local_convolve_CHW_q15_nonsquare`
- `ml\local_convolve_CHW_q7_nonsquare`
- `ml\local_convolve_HWC_q15_nonsquare`
- `ml\local_convolve_HWC_q7_nonsquare`
- `ml\local_depthwise_separable_conv_CHW_q15_nonsquare`
- `ml\local_depthwise_separable_conv_CHW_q7_nonsquare`
- `ml\local_depthwise_separable_conv_HWC_q15_nonsquare`
- `ml\local_depthwise_separable_conv_HWC_q7_nonsquare`
- `ml\local_maxpool_q15_CHW`
- `ml\local_maxpool_q15_HWC`
- `ml\local_maxpool_q7_CHW`
- `ml\local_maxpool_q7_HWC`
- `ml\local_sumpool_q15_CHW`
- `ml\local_sumpool_q15_HWC`
- `ml\local_sumpool_q7_CHW`
- `ml\local_sumpool_q7_HWC`
- `ml\maxpool_run`
- `ml\maxpool_s`
- `ml\sumpool_run`
- `ml\sumpool_s`


<a id="family-layer"></a>
### Layers and model execution

- `ml\avgpool_build`
- `ml\avgpooling_build`
- `ml\conv2d_build`
- `ml\conv2d_trans_build`
- `ml\conv_output_length`
- `ml\conv_trans_output_length`
- `ml\dw_conv2d_build`
- `ml\global_pool_build`
- `ml\kann_layer_conv1d`
- `ml\kann_layer_conv2d`
- `ml\maxpool_build`
- `ml\sumpool_build`


<a id="family-allocate-3"></a>
### Storage preparation and release

- `ml\conv2d_free`


<a id="purpose-recurrent"></a>
## Recurrent layers

- `ml\gru_cell_build`
- `ml\gru_cell_free`
- `ml\gru_cell_run`
- `ml\gru_cell_s`
- `ml\kann_layer_gru`
- `ml\kann_layer_gru2`
- `ml\kann_layer_lstm`
- `ml\kann_layer_rnn`
- `ml\kann_layer_rnn2`
- `ml\kann_rnn_end`
- `ml\kann_rnn_start` — Get an RNN ready for continuous feeding
- `ml\lstm_cell_free`
- `ml\lstm_cell_q7_q15_build`
- `ml\lstm_cell_q7_q15_run`
- `ml\lstm_cell_s`
- `ml\rnn_build`
- `ml\rnn_free`
- `ml\rnn_run`
- `ml\rnn_s`

<a id="purpose-model"></a>
## Model construction and execution


<a id="family-layer-2"></a>
### Layers and model execution

- `ml\BaseLayer`
- `ml\Dense`
- `ml\Input`
- `ml\Output`
- `ml\baselayer_s`
- `ml\check_model_version`
- `ml\default_build`
- `ml\dense_build`
- `ml\dense_run`
- `ml\dense_s`
- `ml\forward_propagation`
- `ml\input_build`
- `ml\input_run`
- `ml\input_s`
- `ml\kann_layer_dense`
- `ml\kann_layer_dense2`
- `ml\kann_layer_dropout`
- `ml\kann_layer_dropout2`
- `ml\kann_layer_input`
- `ml\model_compile`
- `ml\model_io_format`
- `ml\model_run`
- `ml\model_set_callback`
- `ml\model_stat`
- `ml\new_model`
- `ml\nnom_predict`
- `ml\output_build`
- `ml\output_run`
- `ml\output_s`
- `ml\prediction_create`
- `ml\prediction_end`
- `ml\prediction_matrix`
- `ml\prediction_run`
- `ml\prediction_top_k`
- `ml\xtpredict`


<a id="family-nn-pointwise-5"></a>
### Element-wise operations

- `ml\Lambda`
- `ml\border`
- `ml\compute_error`
- `ml\create_network`
- `ml\default_run`
- `ml\dilation`
- `ml\genann_run`
- `ml\initialize_weights`
- `ml\io_init`
- `ml\kann_eval`
- `ml\kann_eval_out`
- `ml\kernel`
- `ml\local_fully_connected_mat_q7_vec_q15`
- `ml\local_fully_connected_mat_q7_vec_q15_opt`
- `ml\local_fully_connected_q7`
- `ml\local_fully_connected_q7_opt`
- `ml\sequencial_compile`
- `ml\simple_cell_run`
- `ml\stride`
- `ml\upsample_run`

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

- `ml\dense_free`
- `ml\free_network`
- `ml\model_delete`
- `ml\model_delete_callback`
- `ml\prediction_delete`


<a id="family-data-2"></a>
### Data and serialization

- `ml\load_network`
- `ml\save_network`


<a id="family-nn-shape-2"></a>
### Shape transformations

- `ml\shape`
- `ml\shape_size`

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

- `ml\backward_propagation`
- `ml\compute_loss`
- `ml\compute_loss_derivative`
- `ml\genann_train`
- `ml\kann_train_fnn1`
- `ml\kann_train_fnn1b`
- `ml\xttrain`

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

- `ml\kad_1minus`
- `ml\kad_add`
- `ml\kad_avg`
- `ml\kad_avg1d`
- `ml\kad_ce_bin`
- `ml\kad_ce_bin_neg`
- `ml\kad_ce_multi`
- `ml\kad_ce_multi_weighted`
- `ml\kad_check_grad`
- `ml\kad_clone`
- `ml\kad_cmul`
- `ml\kad_compile`
- `ml\kad_compile_array` — Compile/linearize a computational graph
- `ml\kad_const`
- `ml\kad_conv1d`
- `ml\kad_conv2d`
- `ml\kad_delete`
- `ml\kad_drand`
- `ml\kad_drand_normal`
- `ml\kad_dropout`
- `ml\kad_eval_at` — Compute the value at a node
- `ml\kad_eval_marked`
- `ml\kad_exp`
- `ml\kad_feed`
- `ml\kad_grad`
- `ml\kad_len`
- `ml\kad_load`
- `ml\kad_log`
- `ml\kad_max1d`
- `ml\kad_max2d`
- `ml\kad_mse`
- `ml\kad_mul`
- `ml\kad_n_pivots`
- `ml\kad_print_graph`
- `ml\kad_rand`
- `ml\kad_relu`
- `ml\kad_reverse`
- `ml\kad_rng`
- `ml\kad_sample_normal`
- `ml\kad_save`
- `ml\kad_saxpy`
- `ml\kad_select`
- `ml\kad_sigm`
- `ml\kad_sin`
- `ml\kad_size_const`
- `ml\kad_size_var`
- `ml\kad_square`
- `ml\kad_srand`
- `ml\kad_stack`
- `ml\kad_stdnorm`
- `ml\kad_sub`
- `ml\kad_switch`
- `ml\kad_sync_dim`
- `ml\kad_tanh`
- `ml\kad_trap_fe`
- `ml\kad_unroll` — Unroll a recurrent computation graph
- `ml\kad_var`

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

- `ml\kad_concat`
- `ml\kad_concat_array`
- `ml\kad_reshape`
- `ml\kad_slice`


<a id="family-nn-matrix"></a>
### Matrix products

- `ml\kad_matmul`


<a id="family-nn-reduce"></a>
### Axis reductions

- `ml\kad_max`
- `ml\kad_reduce_mean`
- `ml\kad_reduce_sum`


<a id="family-nn-normalize-2"></a>
### Normalization

- `ml\kad_softmax`


<a id="family-nn-pointwise-6"></a>
### Element-wise operations

- `ml\kann_cost` — Compute the cost and optionally gradients
- `ml\kann_cost_fnn1`
- `ml\kann_grad_clip`


<a id="family-layer-3"></a>
### Layers and model execution

- `ml\kann_layer_cost`


<a id="purpose-utilities"></a>
## Parameters and support operations

- `ml\UpSample`
- `ml\genann_randomize`
- `ml\kann_RMSprop`
- `ml\kann_apply1`
- `ml\kann_apply1_to`
- `ml\kann_class_error`
- `ml\kann_feed_dim` — Get the size of a feed node, assuming mini-batch size 1
- `ml\kann_find`
- `ml\kann_mt` — Enable/disable multi-threading (requiring pthread)
- `ml\kann_shuffle`
- `ml\kann_switch` — Switch between training and prediction networks (effective only when there are switch nodes)
- `ml\kann_unroll`
- `ml\kann_unroll_array`
- `ml\local_q15_to_q7`
- `ml\local_q7_to_q15`
- `ml\local_q7_to_q15_no_shift`
- `ml\nnom_alignto`
- `ml\nnom_hook_length`
- `ml\nnom_io_length`
- `ml\nnom_set_static_buf`
- `ml\simple_cell_build`
- `ml\simple_cell_s`
- `ml\upsample_build`
- `ml\upsample_s`
- `ml\xtbuild`
- `ml\xtprint`

[All operator groups](../operators.en.md)
