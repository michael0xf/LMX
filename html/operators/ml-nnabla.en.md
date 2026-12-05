# Neural-network computation

Neural-network computation — the NNabla C Runtime library.

[All operator groups](../operators.en.md)

Group: `ml\nnabla`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| NNabla C Runtime | [Help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Adapters](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3) | [Catalog](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx) |

## Contents

- [Tensors, memory and serialization](#purpose-storage)
- [Shapes and axis permutations](#purpose-shape)
- [Elementwise and matrix calculations](#purpose-arithmetic)
- [Activations](#purpose-activation)
- [Convolution and pooling](#purpose-convolution)
- [Model construction and execution](#purpose-model)
- [Training and gradients](#purpose-training)
- [Parameters and support operations](#purpose-utilities)

<a id="purpose-storage"></a>
## Tensors, memory and serialization

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L228)
- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L245)
- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L274)
- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L275)
- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L342)
- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L682)
- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L699)
- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L728)
- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L729)
- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L796)
- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L839)

<a id="purpose-shape"></a>
## Shapes and axis permutations

- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L202)
- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L303)
- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L333)
- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L357)
- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L359)
- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L374)
- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L429)
- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L560)
- [`ml\nnabla\exec_slice`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L577)
- [`ml\nnabla\exec_split`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L584)
- [`ml\nnabla\exec_stack`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L586)
- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L601)
- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L656)
- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L757)
- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L787)
- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L811)
- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L813)
- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L828)

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L158)
- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L163)
- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L165)
- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L180)
- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L181)
- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L216)
- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L224)
- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L263)
- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L279)
- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L280)
- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L282)
- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L286)
- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L287)
- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L290)
- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L292)
- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L306)
- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L308)
- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L313)
- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L314)
- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L315)
- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L336)
- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L345)
- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L361)
- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L362)
- [`ml\nnabla\exec_abs`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L385)
- [`ml\nnabla\exec_add2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L390)
- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L392)
- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L407)
- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L408)
- [`ml\nnabla\exec_div2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L443)
- [`ml\nnabla\exec_exp`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L451)
- [`ml\nnabla\exec_log`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L490)
- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L506)
- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L507)
- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L509)
- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L513)
- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L514)
- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L517)
- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L519)
- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L533)
- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L535)
- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L540)
- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L541)
- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L542)
- [`ml\nnabla\exec_round`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L563)
- [`ml\nnabla\exec_sign`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L572)
- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L588)
- [`ml\nnabla\exec_sum`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L589)
- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L612)
- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L617)
- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L619)
- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L634)
- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L635)
- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L670)
- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L678)
- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L717)
- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L733)
- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L734)
- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L736)
- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L740)
- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L741)
- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L744)
- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L746)
- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L760)
- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L762)
- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L767)
- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L768)
- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L769)
- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L790)
- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L799)
- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L815)
- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L816)
- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L841) — Add callback function to runtime context.

<a id="purpose-activation"></a>
## Activations

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L187)
- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L188)
- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L199)
- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L208)
- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L218)
- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L257)
- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L309)
- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L330)
- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L340)
- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L344)
- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L352)
- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L364)
- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L367)
- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L414)
- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L415)
- [`ml\nnabla\exec_celu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L426)
- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L435)
- [`ml\nnabla\exec_elu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L445)
- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L484)
- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L536)
- [`ml\nnabla\exec_relu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L556)
- [`ml\nnabla\exec_selu`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L567)
- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L570)
- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L578)
- [`ml\nnabla\exec_swish`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L591)
- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L594)
- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L641)
- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L642)
- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L653)
- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L662)
- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L672)
- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L711)
- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L763)
- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L784)
- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L794)
- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L798)
- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L806)
- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L818)
- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L821)

<a id="purpose-convolution"></a>
## Convolution and pooling

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L175)
- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L184)
- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L190)
- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L205)
- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L211)
- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L213)
- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L278)
- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L363)
- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L378)
- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L402)
- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L411)
- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L417)
- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L432)
- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L438)
- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L440)
- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L504)
- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L590)
- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L605)
- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L629)
- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L638)
- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L644)
- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L659)
- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L665)
- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L667)
- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L732)
- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L817)
- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L832)

<a id="purpose-model"></a>
## Model construction and execution

- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L167)
- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L183)
- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L189)
- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L217)
- [`ml\nnabla\exec_affine`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L393)
- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L410)
- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L416)
- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L444)
- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L621)
- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L637)
- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L643)
- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L671)
- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L842)
- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L843) — return c runtime version string
- [`ml\nnabla\rt_forward`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L844) — Execute feed forward calculation.
- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L845)
- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L846) — Initialize runtime context with parsing nn_network_t.
- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L847) — Get input buffer at index
- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L848) — Get dimension of input data at index
- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L849) — Shape size at shape_index.
- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L850) — Size of input data at index
- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L851) — Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L852) — return nnabla version string
- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L853)
- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L854) — return nnb version number
- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L855) — Get number of network inputs.
- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L856) — Get number of network outputs.
- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L857) — Get output buffer at index
- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L858) — Get dimension of output data at index
- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L859) — Shape size at shape_index.
- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L860) — Size of output data at index
- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L861) — Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on.
- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L862)
- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L863)
- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L864)
- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L865)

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

Conditions of this example:

- This fixed expected value applies to the retained runtime snapshot, whose NN_BINARY_FORMAT_VERSION is 3; it is not a claim about future releases.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx)

<a id="purpose-training"></a>
## Training and gradients

- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L350)
- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L804)

<a id="purpose-utilities"></a>
## Parameters and support operations

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L455)
- [`ml\nnabla\exec_identity`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L472)
- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L501)
- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L502)
- [`ml\nnabla\exec_pad`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L530)
- [`ml\nnabla\exec_shift`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L569)
- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx#L840)

[All operator groups](../operators.en.md)
