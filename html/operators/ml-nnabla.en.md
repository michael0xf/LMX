# Neural-network computation

Neural-network computation — the NNabla C Runtime library.

[All operator groups](../operators.en.md)

Group: `ml\nnabla`.

Prepare the context, input tensors and storage before executing a network and reading its outputs. Individual operations use function contexts; serialized-network format and tensor parameters are specified separately.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| NNabla C Runtime | [Help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Adapters](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3) | Executes NNabla networks with explicit tensors and function contexts. |

## Contents

- [Tensors, memory and serialization](#purpose-storage)
- [Shapes and axis permutations](#purpose-shape)
- [Elementwise and matrix calculations](#purpose-arithmetic)
- [Activations](#purpose-activation)
- [Convolution and pooling](#purpose-convolution)
- [Model construction and execution](#purpose-model)
- [Parameters and support operations](#purpose-utilities)

<a id="purpose-storage"></a>
## Tensors, memory and serialization

- `ml\nnabla\allocate_flip_local_context`
- `ml\nnabla\allocate_identity_local_context`
- `ml\nnabla\allocate_matrix_diag_local_context`
- `ml\nnabla\allocate_matrix_diag_part_local_context`
- `ml\nnabla\allocate_shift_local_context`
- `ml\nnabla\free_flip_local_context`
- `ml\nnabla\free_identity_local_context`
- `ml\nnabla\free_matrix_diag_local_context`
- `ml\nnabla\free_matrix_diag_part_local_context`
- `ml\nnabla\free_shift_local_context`
- `ml\nnabla\lmx_nnabla_initialize_nnb`

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

- `ml\nnabla\free_slice_local_context`
- `ml\nnabla\allocate_slice_local_context`
- `ml\nnabla\allocate_concatenate_local_context`
- `ml\nnabla\allocate_pad_local_context`
- `ml\nnabla\allocate_reshape_local_context`
- `ml\nnabla\allocate_split_local_context`
- `ml\nnabla\allocate_stack_local_context`
- `ml\nnabla\allocate_transpose_local_context`
- `ml\nnabla\exec_concatenate`
- `ml\nnabla\exec_reshape`
- `ml\nnabla\exec_slice`
- `ml\nnabla\exec_split`
- `ml\nnabla\exec_stack`
- `ml\nnabla\exec_transpose`
- `ml\nnabla\free_concatenate_local_context`
- `ml\nnabla\free_pad_local_context`
- `ml\nnabla\free_reshape_local_context`
- `ml\nnabla\free_split_local_context`
- `ml\nnabla\free_stack_local_context`
- `ml\nnabla\free_transpose_local_context`

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

- `ml\nnabla\allocate_abs_local_context`
- `ml\nnabla\allocate_add2_local_context`
- `ml\nnabla\allocate_add_scalar_local_context`
- `ml\nnabla\allocate_div2_local_context`
- `ml\nnabla\allocate_exp_local_context`
- `ml\nnabla\allocate_log_local_context`
- `ml\nnabla\allocate_maximum2_local_context`
- `ml\nnabla\allocate_maximum_scalar_local_context`
- `ml\nnabla\allocate_minimum2_local_context`
- `ml\nnabla\allocate_minimum_scalar_local_context`
- `ml\nnabla\allocate_mul2_local_context`
- `ml\nnabla\allocate_mul_scalar_local_context`
- `ml\nnabla\allocate_pow2_local_context`
- `ml\nnabla\allocate_pow_scalar_local_context`
- `ml\nnabla\allocate_r_div_scalar_local_context`
- `ml\nnabla\allocate_r_pow_scalar_local_context`
- `ml\nnabla\allocate_r_sub_scalar_local_context`
- `ml\nnabla\allocate_round_local_context`
- `ml\nnabla\allocate_sign_local_context`
- `ml\nnabla\allocate_sub2_local_context`
- `ml\nnabla\exec_abs`
- `ml\nnabla\exec_add2`
- `ml\nnabla\exec_add_scalar`
- `ml\nnabla\exec_div2`
- `ml\nnabla\exec_exp`
- `ml\nnabla\exec_log`
- `ml\nnabla\exec_maximum2`
- `ml\nnabla\exec_maximum_scalar`
- `ml\nnabla\exec_minimum2`
- `ml\nnabla\exec_minimum_scalar`
- `ml\nnabla\exec_mul2`
- `ml\nnabla\exec_mul_scalar`
- `ml\nnabla\exec_pow2`
- `ml\nnabla\exec_pow_scalar`
- `ml\nnabla\exec_r_div_scalar`
- `ml\nnabla\exec_r_pow_scalar`
- `ml\nnabla\exec_r_sub_scalar`
- `ml\nnabla\exec_round`
- `ml\nnabla\exec_sign`
- `ml\nnabla\exec_sub2`
- `ml\nnabla\free_abs_local_context`
- `ml\nnabla\free_add2_local_context`
- `ml\nnabla\free_add_scalar_local_context`
- `ml\nnabla\free_div2_local_context`
- `ml\nnabla\free_exp_local_context`
- `ml\nnabla\free_log_local_context`
- `ml\nnabla\free_maximum2_local_context`
- `ml\nnabla\free_maximum_scalar_local_context`
- `ml\nnabla\free_minimum2_local_context`
- `ml\nnabla\free_minimum_scalar_local_context`
- `ml\nnabla\free_mul2_local_context`
- `ml\nnabla\free_mul_scalar_local_context`
- `ml\nnabla\free_pow2_local_context`
- `ml\nnabla\free_pow_scalar_local_context`
- `ml\nnabla\free_r_div_scalar_local_context`
- `ml\nnabla\free_r_pow_scalar_local_context`
- `ml\nnabla\free_r_sub_scalar_local_context`
- `ml\nnabla\free_round_local_context`
- `ml\nnabla\free_sign_local_context`
- `ml\nnabla\free_sub2_local_context`


<a id="family-nn-matrix"></a>
### Matrix products

- `ml\nnabla\allocate_batch_matmul_local_context`
- `ml\nnabla\exec_batch_matmul`
- `ml\nnabla\free_batch_matmul_local_context`


<a id="family-nn-normalize"></a>
### Normalization

- `ml\nnabla\allocate_batch_normalization_local_context`
- `ml\nnabla\exec_batch_normalization`
- `ml\nnabla\free_batch_normalization_local_context`


<a id="family-nn-context"></a>
### Functions and their contexts

- `ml\nnabla\allocate_mean_subtraction_local_context`
- `ml\nnabla\exec_mean_subtraction`
- `ml\nnabla\free_mean_subtraction_local_context`


<a id="family-nn-reduce"></a>
### Axis reductions

- `ml\nnabla\allocate_sum_local_context`
- `ml\nnabla\exec_sum`
- `ml\nnabla\free_sum_local_context`


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-activation"></a>
### Activation functions

- `ml\nnabla\allocate_binary_sigmoid_local_context`
- `ml\nnabla\allocate_binary_tanh_local_context`
- `ml\nnabla\allocate_crelu_local_context`
- `ml\nnabla\allocate_leaky_relu_local_context`
- `ml\nnabla\allocate_prelu_local_context`
- `ml\nnabla\allocate_relu_local_context`
- `ml\nnabla\allocate_sigmoid_local_context`
- `ml\nnabla\allocate_tanh_local_context`
- `ml\nnabla\exec_binary_sigmoid`
- `ml\nnabla\exec_binary_tanh`
- `ml\nnabla\exec_crelu`
- `ml\nnabla\exec_leaky_relu`
- `ml\nnabla\exec_prelu`
- `ml\nnabla\exec_relu`
- `ml\nnabla\exec_sigmoid`
- `ml\nnabla\exec_tanh`
- `ml\nnabla\free_binary_sigmoid_local_context`
- `ml\nnabla\free_binary_tanh_local_context`
- `ml\nnabla\free_crelu_local_context`
- `ml\nnabla\free_leaky_relu_local_context`
- `ml\nnabla\free_prelu_local_context`
- `ml\nnabla\free_relu_local_context`
- `ml\nnabla\free_sigmoid_local_context`
- `ml\nnabla\free_tanh_local_context`


<a id="family-nn-context-2"></a>
### Functions and their contexts

- `ml\nnabla\allocate_celu_local_context`
- `ml\nnabla\allocate_elu_local_context`
- `ml\nnabla\allocate_selu_local_context`
- `ml\nnabla\allocate_swish_local_context`
- `ml\nnabla\exec_celu`
- `ml\nnabla\exec_elu`
- `ml\nnabla\exec_selu`
- `ml\nnabla\exec_swish`
- `ml\nnabla\free_celu_local_context`
- `ml\nnabla\free_elu_local_context`
- `ml\nnabla\free_selu_local_context`
- `ml\nnabla\free_swish_local_context`


<a id="family-nn-normalize-2"></a>
### Normalization

- `ml\nnabla\allocate_softmax_local_context`
- `ml\nnabla\exec_softmax`
- `ml\nnabla\free_softmax_local_context`


<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

- `ml\nnabla\allocate_average_pooling_local_context`
- `ml\nnabla\allocate_binary_connect_convolution_local_context`
- `ml\nnabla\allocate_binary_weight_convolution_local_context`
- `ml\nnabla\allocate_convolution_local_context`
- `ml\nnabla\allocate_deconvolution_local_context`
- `ml\nnabla\allocate_depthwise_convolution_local_context`
- `ml\nnabla\allocate_max_pooling_local_context`
- `ml\nnabla\allocate_sum_pooling_local_context`
- `ml\nnabla\allocate_unpooling_local_context`
- `ml\nnabla\exec_average_pooling`
- `ml\nnabla\exec_binary_connect_convolution`
- `ml\nnabla\exec_binary_weight_convolution`
- `ml\nnabla\exec_convolution`
- `ml\nnabla\exec_deconvolution`
- `ml\nnabla\exec_depthwise_convolution`
- `ml\nnabla\exec_max_pooling`
- `ml\nnabla\exec_sum_pooling`
- `ml\nnabla\exec_unpooling`
- `ml\nnabla\free_average_pooling_local_context`
- `ml\nnabla\free_binary_connect_convolution_local_context`
- `ml\nnabla\free_binary_weight_convolution_local_context`
- `ml\nnabla\free_convolution_local_context`
- `ml\nnabla\free_deconvolution_local_context`
- `ml\nnabla\free_depthwise_convolution_local_context`
- `ml\nnabla\free_max_pooling_local_context`
- `ml\nnabla\free_sum_pooling_local_context`
- `ml\nnabla\free_unpooling_local_context`

<a id="purpose-model"></a>
## Model construction and execution

- `ml\nnabla\rt_add_callback` — Add callback function to runtime context.
- `ml\nnabla\allocate_affine_local_context`
- `ml\nnabla\allocate_binary_connect_affine_local_context`
- `ml\nnabla\allocate_binary_weight_affine_local_context`
- `ml\nnabla\allocate_dropout_local_context`
- `ml\nnabla\exec_affine`
- `ml\nnabla\exec_binary_connect_affine`
- `ml\nnabla\exec_binary_weight_affine`
- `ml\nnabla\exec_dropout`
- `ml\nnabla\free_affine_local_context`
- `ml\nnabla\free_binary_connect_affine_local_context`
- `ml\nnabla\free_binary_weight_affine_local_context`
- `ml\nnabla\free_dropout_local_context`
- `ml\nnabla\rt_allocate_context`
- `ml\nnabla\rt_c_runtime_version` — return c runtime version string
- `ml\nnabla\rt_forward` — Execute feed forward calculation.
- `ml\nnabla\rt_free_context`
- `ml\nnabla\rt_initialize_context` — Initialize runtime context with parsing nn_network_t.
- `ml\nnabla\rt_input_buffer` — Get input buffer at index
- `ml\nnabla\rt_input_dimension` — Get dimension of input data at index
- `ml\nnabla\rt_input_shape` — Shape size at shape_index.
- `ml\nnabla\rt_input_size` — Size of input data at index
- `ml\nnabla\rt_input_variable` — Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- `ml\nnabla\rt_nnabla_version` — return nnabla version string
- `ml\nnabla\rt_nnb_revision`
- `ml\nnabla\rt_nnb_version` — return nnb version number
- `ml\nnabla\rt_num_of_input` — Get number of network inputs.
- `ml\nnabla\rt_num_of_output` — Get number of network outputs.
- `ml\nnabla\rt_output_buffer` — Get output buffer at index
- `ml\nnabla\rt_output_dimension` — Get dimension of output data at index
- `ml\nnabla\rt_output_shape` — Shape size at shape_index.
- `ml\nnabla\rt_output_size` — Size of output data at index
- `ml\nnabla\rt_output_variable` — Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- `ml\nnabla\rt_set_free`
- `ml\nnabla\rt_set_malloc`
- `ml\nnabla\rt_set_variable_free`
- `ml\nnabla\rt_set_variable_malloc`

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Example: `ml\nnabla\rt_nnb_version`

Read the binary-format version expected by the pinned runtime before admitting a serialized network.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_ba13fbc7a4db6d45\invoke()
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Results in order: `3`.


Conditions of this example:

- This fixed expected value applies to the retained runtime snapshot, whose NN_BINARY_FORMAT_VERSION is 3; it is not a claim about future releases.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L59)


<a id="purpose-utilities"></a>
## Parameters and support operations

- `ml\nnabla\exec_flip`
- `ml\nnabla\exec_identity`
- `ml\nnabla\exec_matrix_diag`
- `ml\nnabla\exec_matrix_diag_part`
- `ml\nnabla\exec_pad`
- `ml\nnabla\exec_shift`
- `ml\nnabla\lmx_nnabla_validate_nnb`

[All operator groups](../operators.en.md)
