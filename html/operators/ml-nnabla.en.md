# Neural-network computation

Neural-network computation — the NNabla C Runtime library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\nnabla`.

Prepare the context, input tensors and storage before executing a network and reading its outputs. Individual operations use function contexts; serialized-network format and tensor parameters are specified separately.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| NNabla C Runtime | [Help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L2789) | Executes NNabla networks with explicit tensors and function contexts. |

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

| Arguments | Meaning and use |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace. |
| `data`, `size` | Serialized-network buffer and its byte size for NNB reading/validation. |
| `context` | Runtime context to bind to the loaded NNB network. |

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3105)
- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3110)
- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3125)
- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3130)
- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3230)
- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3725)
- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3730)
- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3745)
- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3750)
- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3850)
- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2822)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3865)
- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3245)
- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3060)
- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3175)
- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3215)
- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3255)
- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3260)
- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3290)
- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L3370)
- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L3525)
- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L3555)
- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L3565)
- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L3570)
- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L3600)
- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3680)
- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3795)
- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3835)
- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3875)
- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3880)
- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3910)

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2990)
- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2995)
- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3000)
- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3085)
- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3100)
- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3120)
- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3140)
- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3145)
- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3155)
- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3160)
- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3165)
- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3170)
- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3180)
- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3185)
- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3195)
- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3200)
- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3205)
- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3220)
- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3240)
- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3265)
- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L3300)
- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L3305)
- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3310)
- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L3395)
- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L3410)
- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L3430)
- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L3450)
- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3455)
- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L3465)
- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3470)
- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L3475)
- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3480)
- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L3490)
- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3495)
- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3505)
- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3510)
- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L3515)
- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L3530)
- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L3550)
- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L3575)
- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3610)
- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3615)
- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3620)
- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3705)
- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3720)
- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3740)
- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3760)
- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3765)
- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3775)
- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3780)
- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3785)
- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3790)
- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3800)
- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3805)
- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3815)
- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3820)
- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3825)
- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3840)
- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3860)
- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3885)


<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3015)
- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L3325)
- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3635)


<a id="family-nn-normalize"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3020)
- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L3330)
- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3640)


<a id="family-nn-context"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3150)
- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L3460)
- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3770)


<a id="family-nn-reduce"></a>
### Axis reductions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3270)
- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L3580)
- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3890)


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-activation"></a>
### Activation functions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3035)
- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3040)
- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3070)
- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3115)
- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3190)
- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3210)
- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3235)
- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3285)
- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L3345)
- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L3350)
- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L3380)
- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L3425)
- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L3500)
- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L3520)
- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L3545)
- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L3595)
- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3655)
- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3660)
- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3690)
- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3735)
- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3810)
- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3830)
- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3855)
- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3905)


<a id="family-nn-context-2"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3055)
- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3095)
- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3225)
- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3280)
- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L3365)
- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L3405)
- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L3535)
- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L3590)
- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3675)
- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3715)
- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3845)
- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3900)


<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3250)
- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L3560)
- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3870)


<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3010)
- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3030)
- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3050)
- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3065)
- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3075)
- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3080)
- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3135)
- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3275)
- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3295)
- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L3320)
- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L3340)
- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L3360)
- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L3375)
- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L3385)
- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L3390)
- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L3445)
- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L3585)
- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L3605)
- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3630)
- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3650)
- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3670)
- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3685)
- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3695)
- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3700)
- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3755)
- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3895)
- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3915)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `context`, `network` | Runtime context and NNB network description. |
| `index`, `shape_index` | Input/output index and axis index; `*_size` returns element count, `*_shape` the selected axis size. |
| `f`, `type`, `allocate_local_context` | Function object, function type and local-state allocation callback for registering an operation. |
| `user_malloc`, `user_free` | Runtime variable allocation and release callbacks. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L2809) — Add callback function to runtime context.
- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3005)
- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3025)
- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3045)
- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3090)
- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L3315)
- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L3335)
- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L3355)
- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L3400)
- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3625)
- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3645)
- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3665)
- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3710)
- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2949)
- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2897) — return c runtime version string
- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L2954) — Execute feed forward calculation.
- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2959)
- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L2980) — Initialize runtime context with parsing nn_network_t.
- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2834) — Get input buffer at index
- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2839) — Get dimension of input data at index
- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2882) — Shape size at shape_index.
- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2844) — Size of input data at index
- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2849) — Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2902) — return nnabla version string
- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2907)
- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L3924) — return nnb version number
- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L2964) — Get number of network inputs.
- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L2969) — Get number of network outputs.
- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2854) — Get output buffer at index
- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2859) — Get dimension of output data at index
- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2887) — Shape size at shape_index.
- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2864) — Size of output data at index
- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2869) — Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L2918)
- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2933)
- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L2923)
- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2938)

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Example: `ml\nnabla\rt_nnb_version`

Read the binary-format version expected by the pinned runtime before admitting a serialized network.

```lmx
Examples:
    usage:
        return: int
        run:
            return: ml\nnabla\rt_nnb_version()
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Results in order: `3`.


Conditions of this example:

- This fixed expected value applies to the retained runtime snapshot, whose NN_BINARY_FORMAT_VERSION is 3; it is not a claim about future releases.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L61)


<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace. |
| `data`, `size` | Serialized-network buffer and its byte size for NNB reading/validation. |

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L3415)
- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L3420)
- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L3435)
- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L3440)
- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L3485)
- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L3540)
- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2796)

[All operator groups](../operators.en.md)
