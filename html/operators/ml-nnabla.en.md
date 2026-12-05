# Neural-network computation

Neural-network computation — the NNabla C Runtime library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\nnabla`.

Prepare the context, input tensors and storage before executing a network and reading its outputs. Individual operations use function contexts; serialized-network format and tensor parameters are specified separately.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| NNabla C Runtime | [Help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L3088) | Executes NNabla networks with explicit tensors and function contexts. |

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

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6387)
- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6388)
- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6391)
- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6392)
- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6412)
- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6511)
- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6512)
- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6515)
- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6516)
- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6536)
- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L6550)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6539)
- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6415)
- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6378)
- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6401)
- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6409)
- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6417)
- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6418)
- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6424)
- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L6440)
- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L6471)
- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L6477)
- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L6479)
- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L6480)
- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L6486)
- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6502)
- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6525)
- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6533)
- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6541)
- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6542)
- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6548)

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6364)
- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6365)
- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6366)
- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6383)
- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6386)
- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6390)
- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6394)
- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6395)
- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6397)
- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6398)
- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6399)
- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6400)
- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6402)
- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6403)
- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6405)
- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6406)
- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6407)
- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6410)
- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6414)
- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6419)
- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L6426)
- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L6427)
- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6428)
- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L6445)
- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L6448)
- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L6452)
- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L6456)
- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6457)
- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L6459)
- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6460)
- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L6461)
- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6462)
- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L6464)
- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6465)
- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6467)
- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6468)
- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6469)
- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L6472)
- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L6476)
- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L6481)
- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6488)
- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6489)
- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6490)
- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6507)
- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6510)
- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6514)
- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6518)
- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6519)
- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6521)
- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6522)
- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6523)
- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6524)
- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6526)
- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6527)
- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6529)
- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6530)
- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6531)
- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6534)
- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6538)
- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6543)


<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6369)
- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L6431)
- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6493)


<a id="family-nn-normalize"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6370)
- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L6432)
- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6494)


<a id="family-nn-context"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6396)
- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L6458)
- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6520)


<a id="family-nn-reduce"></a>
### Axis reductions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6420)
- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L6482)
- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6544)


<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-activation"></a>
### Activation functions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6373)
- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6374)
- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6380)
- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6389)
- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6404)
- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6408)
- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6413)
- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6423)
- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L6435)
- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L6436)
- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L6442)
- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L6451)
- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L6466)
- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L6470)
- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L6475)
- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L6485)
- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6497)
- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6498)
- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6504)
- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6513)
- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6528)
- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6532)
- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6537)
- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6547)


<a id="family-nn-context-2"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6377)
- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6385)
- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6411)
- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6422)
- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L6439)
- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L6447)
- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L6473)
- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L6484)
- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6501)
- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6509)
- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6535)
- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6546)


<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6416)
- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L6478)
- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6540)


<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6368)
- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6372)
- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6376)
- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6379)
- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6381)
- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6382)
- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6393)
- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6421)
- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6425)
- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6430)
- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6434)
- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6438)
- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6441)
- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L6443)
- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6444)
- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6455)
- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6483)
- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L6487)
- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6492)
- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6496)
- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6500)
- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6503)
- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6505)
- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6506)
- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6517)
- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6545)
- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6549)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `context`, `network` | Runtime context and NNB network description. |
| `index`, `shape_index` | Input/output index and axis index; `*_size` returns element count, `*_shape` the selected axis size. |
| `f`, `type`, `allocate_local_context` | Function object, function type and local-state allocation callback for registering an operation. |
| `user_malloc`, `user_free` | Runtime variable allocation and release callbacks. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L6552) — Add callback function to runtime context.
- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6367)
- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6371)
- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6375)
- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6384)
- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L6429)
- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L6433)
- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L6437)
- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L6446)
- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6491)
- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6495)
- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6499)
- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6508)
- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L6553)
- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L6554) — return c runtime version string
- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L6555) — Execute feed forward calculation.
- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L6556)
- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L6557) — Initialize runtime context with parsing nn_network_t.
- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L6558) — Get input buffer at index
- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L6559) — Get dimension of input data at index
- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L6560) — Shape size at shape_index.
- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L6561) — Size of input data at index
- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L6562) — Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L6563) — return nnabla version string
- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L6564)
- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L6565) — return nnb version number
- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L6566) — Get number of network inputs.
- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L6567) — Get number of network outputs.
- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L6568) — Get output buffer at index
- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L6569) — Get dimension of output data at index
- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L6570) — Shape size at shape_index.
- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L6571) — Size of output data at index
- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L6572) — Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L6573)
- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6574)
- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L6575)
- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6576)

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

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L6449)
- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L6450)
- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L6453)
- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L6454)
- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L6463)
- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L6474)
- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L6551)

[All operator groups](../operators.en.md)
