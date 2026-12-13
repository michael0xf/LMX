# nnabla_c_runtime:nnabla_c_runtime — method reference

Pinned source version: `v1.38.0 (release tag); shipped NNabla header 1.34.0.dev1; C runtime 1.2.0.dev1_c1; NNB 2–3; compiled API level 44`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `rt_nnb_version`

A saved NNabla model declares binary format 3. Compare it with the format expected by the runtime.

```lm2
MatchesModelVersion:
    return: int
    run:
        const: int: version := ml\nnabla\nnabla_c_runtime\rt_nnb_version()
        return: version = 3
```

Both versions are 3 here. The reader must still check the model dimensions and contents.

[`rt_nnb_version`](#method-capi_ba13fbc7a4db6d45)

## Practical examples

- [Applying ReLU to a tensor](#scenario-more_science_relu_tensor)

## Function examples

[`exec_abs`](#worked-capi_7086e769364ea4bd) · [`exec_batch_matmul`](#worked-capi_1af3c3f7fbccb42f) · [`exec_batch_normalization`](#worked-capi_1c38ae42c07e6d5a) · [`exec_depthwise_convolution`](#worked-capi_f4615defc46f9b8a)

[`exec_elu`](#worked-capi_553420b88ae17257) · [`exec_mean_subtraction`](#worked-capi_b63a70e5b2148838) · [`exec_pad`](#worked-capi_4d1bf3072e26bec3) · [`exec_relu`](#worked-capi_042a9c4f38cc5ef9)

[`exec_slice`](#worked-capi_8b99bffc782babe6) · [`exec_softmax`](#worked-capi_37a9350ce8f5a4e4) · [`exec_sum`](#worked-capi_a05a946e247687a2) · [`free_flip_local_context`](#worked-capi_b4aaf2256969bab9)

[`rt_input_size`](#worked-capi_8687f6f531099ef7)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5053ff09decb8782"></a>
## `allocate_abs_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_abs_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_abs_local_context`](../ml.lm2#L2346):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_abs_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Abs

</details>

**C implementation:** [abs.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-39)

Source: [abs.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-38) · [functions.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2215) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2221) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2221 (nnabla_c_runtime: allocate_abs_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2221) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9ec1a82c1083b50d"></a>
## `allocate_add2_local_context`

Allocate Add2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_add2_local_context`](../ml.lm2#L2352):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Add2

</details>

**C implementation:** [add2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-28)

Source: [add2.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-27) · [functions.h:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1414) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1415) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1415 (nnabla_c_runtime: allocate_add2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1415) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_3d0e2bc3ff24ae3e"></a>
## `allocate_add_scalar_local_context`

Allocate AddScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_add_scalar_local_context`](../ml.lm2#L2358):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

AddScalar

</details>

**C implementation:** [add_scalar.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-29)

Source: [add_scalar.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-28) · [functions.h:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1555) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1556) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1556 (nnabla_c_runtime: allocate_add_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1556) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_2c27f6f45e1ca536"></a>
## `allocate_affine_local_context`

Allocate Affine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_affine_local_context`](../ml.lm2#L2364):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_affine_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Affine

</details>

**C implementation:** [affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-27)

Source: [affine.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-26) · [functions.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-106) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-107) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:107 (nnabla_c_runtime: allocate_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-107) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_94cb100905f18b80"></a>
## `allocate_average_pooling_local_context`

Allocate AveragePooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_average_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_average_pooling_local_context`](../ml.lm2#L2370):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(input_f)
```

**C implementation:** [average_pooling.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-22)

Source: [functions.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-416) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-417) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:417 (nnabla_c_runtime: allocate_average_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-417) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_2e6de29dee3316fc"></a>
## `allocate_batch_matmul_local_context`

Allocate BatchMatmul local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_matmul_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_batch_matmul_local_context`](../ml.lm2#L2376):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

BatchMatmul

</details>

**C implementation:** [batch_matmul.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-48)

Source: [batch_matmul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-47) · [functions.h:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2279) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2280) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2280 (nnabla_c_runtime: allocate_batch_matmul_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2280) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_fa6fb2d6c48d434e"></a>
## `allocate_batch_normalization_local_context`

Allocate BatchNormalization local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_normalization_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_batch_normalization_local_context`](../ml.lm2#L2382):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

BatchNormalization

</details>

**C implementation:** [batch_normalization.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-38)

Source: [batch_normalization.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-36) · [functions.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-924) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-926) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:926 (nnabla_c_runtime: allocate_batch_normalization_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-926) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1ee0eaf67601c714"></a>
## `allocate_binary_connect_affine_local_context`

Allocate BinaryConnectAffine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_connect_affine_local_context`](../ml.lm2#L2388):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

BinaryConnectAffine

</details>

**C implementation:** [binary_connect_affine.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-26)

Source: [binary_connect_affine.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-24) · [functions.h:3966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3966) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3968) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3968 (nnabla_c_runtime: allocate_binary_connect_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3968) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e2e3bb43d74776db"></a>
## `allocate_binary_connect_convolution_local_context`

Allocate BinaryConnectConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_connect_convolution_local_context`](../ml.lm2#L2394):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(input_f)
```

**C implementation:** [binary_connect_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-29)

Source: [functions.h:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3991) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3993) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3993 (nnabla_c_runtime: allocate_binary_connect_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3993) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_19fb4dcc0e3a0dda"></a>
## `allocate_binary_sigmoid_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_sigmoid_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_sigmoid_local_context`](../ml.lm2#L2400):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

@}

/////////////////////////////////////////////////////////////////////////////

BinarySigmoid

</details>

**C implementation:** [binary_sigmoid.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-36)

Source: [binary_sigmoid.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-35) · [functions.h:3922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3922) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3934) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3934 (nnabla_c_runtime: allocate_binary_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3934) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_c84735183e4303a9"></a>
## `allocate_binary_tanh_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_tanh_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_tanh_local_context`](../ml.lm2#L2406):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

BinaryTanh

</details>

**C implementation:** [binary_tanh.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-36)

Source: [binary_tanh.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-35) · [functions.h:3941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3941) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3947) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3947 (nnabla_c_runtime: allocate_binary_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3947) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9b1aee2d1821ef7f"></a>
## `allocate_binary_weight_affine_local_context`

Allocate BinaryWeightAffine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_weight_affine_local_context`](../ml.lm2#L2412):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

BinaryWeightAffine

</details>

**C implementation:** [binary_weight_affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-27)

Source: [binary_weight_affine.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-25) · [functions.h:4013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4013) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4015) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4015 (nnabla_c_runtime: allocate_binary_weight_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4015) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_da2acd6ad9615584"></a>
## `allocate_binary_weight_convolution_local_context`

Allocate BinaryWeightConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_binary_weight_convolution_local_context`](../ml.lm2#L2418):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(input_f)
```

**C implementation:** [binary_weight_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-29)

Source: [functions.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4038) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4040) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4040 (nnabla_c_runtime: allocate_binary_weight_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4040) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_27736f5621e9abb5"></a>
## `allocate_celu_local_context`

Allocate CELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_celu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_celu_local_context`](../ml.lm2#L2424):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_celu_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

CELU

</details>

**C implementation:** [celu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-39)

Source: [celu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-38) · [functions.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-708) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-709) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:709 (nnabla_c_runtime: allocate_celu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-709) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_93d71af56bc1c8e4"></a>
## `allocate_concatenate_local_context`

Allocate Concatenate local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_concatenate_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_concatenate_local_context`](../ml.lm2#L2430):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_concatenate_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Concatenate

</details>

**C implementation:** [concatenate.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-39)

Source: [concatenate.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-38) · [functions.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2512) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2513) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2513 (nnabla_c_runtime: allocate_concatenate_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2513) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_c801c84e1c7dd0a9"></a>
## `allocate_convolution_local_context`

Allocate Convolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_convolution_local_context`](../ml.lm2#L2436):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_convolution_local_context(input_f)
```

**C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-35) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-35)

Source: [functions.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-204) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-205) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:205 (nnabla_c_runtime: allocate_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-205) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_776cd883c107ccb1"></a>
## `allocate_crelu_local_context`

Allocate CReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_crelu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_crelu_local_context`](../ml.lm2#L2442):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_crelu_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

CReLU

</details>

**C implementation:** [crelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-39)

Source: [crelu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-38) · [functions.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-688) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-689) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:689 (nnabla_c_runtime: allocate_crelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-689) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d3a6651e9f76a17c"></a>
## `allocate_deconvolution_local_context`

Allocate Deconvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_deconvolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_deconvolution_local_context`](../ml.lm2#L2448):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Deconvolution

</details>

**C implementation:** [deconvolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-52)

Source: [deconvolution.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-51) · [functions.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-303) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-304) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:304 (nnabla_c_runtime: allocate_deconvolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-304) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b6599fcf28bc6a07"></a>
## `allocate_depthwise_convolution_local_context`

Allocate DepthwiseConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_depthwise_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_depthwise_convolution_local_context`](../ml.lm2#L2454):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(input_f)
```

**C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-27) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-25)

Source: [functions.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-277) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-279) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:279 (nnabla_c_runtime: allocate_depthwise_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-279) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_dd05833c327893a0"></a>
## `allocate_div2_local_context`

Allocate Div2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_div2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_div2_local_context`](../ml.lm2#L2460):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_div2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Div2

</details>

**C implementation:** [div2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-28)

Source: [div2.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-27) · [functions.h:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1516) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1517) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1517 (nnabla_c_runtime: allocate_div2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1517) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_aa03fb2f4583d043"></a>
## `allocate_dropout_local_context`

Allocate Dropout local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_dropout_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_dropout_local_context`](../ml.lm2#L2466):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_dropout_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Dropout

</details>

**C implementation:** [dropout.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-34)

Source: [dropout.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-33) · [functions.h:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3347) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3348) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3348 (nnabla_c_runtime: allocate_dropout_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3348) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6931f941e795126e"></a>
## `allocate_elu_local_context`

Allocate ELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_elu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_elu_local_context`](../ml.lm2#L2472):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_elu_local_context(input_f)
```

**C implementation:** [elu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-26)

Source: [functions.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-649) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-650) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:650 (nnabla_c_runtime: allocate_elu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-650) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_435073533d505420"></a>
## `allocate_exp_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_exp_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_exp_local_context`](../ml.lm2#L2478):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_exp_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Exp

</details>

**C implementation:** [exp.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-38)

Source: [exp.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-37) · [functions.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2228) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2234) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2234 (nnabla_c_runtime: allocate_exp_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2234) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_36991db850eabe56"></a>
## `allocate_flip_local_context`

Allocate Flip local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_flip_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_flip_local_context`](../ml.lm2#L2484):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_flip_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Flip

</details>

**C implementation:** [flip.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-38)

Source: [flip.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-37) · [functions.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2714) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2715) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2715 (nnabla_c_runtime: allocate_flip_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2715) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_392539d46c2ad35a"></a>
## `allocate_identity_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_identity_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_identity_local_context`](../ml.lm2#L2490):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_identity_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Identity

</details>

**C implementation:** [identity.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-35)

Source: [identity.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-34) · [functions.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2254) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2260) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2260 (nnabla_c_runtime: allocate_identity_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2260) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9c57e20451a117c5"></a>
## `allocate_leaky_relu_local_context`

Allocate LeakyReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_leaky_relu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_leaky_relu_local_context`](../ml.lm2#L2496):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

LeakyReLU

</details>

**C implementation:** [leakyrelu.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-28)

Source: [leakyrelu.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-27) · [functions.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-592) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-593) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:593 (nnabla_c_runtime: allocate_leaky_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-593) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_fc0494b0ecfa5eb2"></a>
## `allocate_log_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_log_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_log_local_context`](../ml.lm2#L2502):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_log_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Log

</details>

**C implementation:** [log.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-37)

Source: [log.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-36) · [functions.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2241) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2247) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2247 (nnabla_c_runtime: allocate_log_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2247) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_acefa5d7f14cdfc5"></a>
## `allocate_matrix_diag_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_matrix_diag_local_context`](../ml.lm2#L2508):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MatrixDiag

</details>

**C implementation:** [matrix_diag.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-36)

Source: [matrix_diag.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-35) · [functions.h:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2811) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2817) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2817 (nnabla_c_runtime: allocate_matrix_diag_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2817) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_52265642c0302fbe"></a>
## `allocate_matrix_diag_part_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_part_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_matrix_diag_part_local_context`](../ml.lm2#L2514):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MatrixDiag

</details>

**C implementation:** [matrix_diag_part.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-36)

Source: [matrix_diag_part.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-35) · [functions.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2824) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2830) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2830 (nnabla_c_runtime: allocate_matrix_diag_part_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2830) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6219b501b40f60ee"></a>
## `allocate_max_pooling_local_context`

Allocate MaxPooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_max_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_max_pooling_local_context`](../ml.lm2#L2520):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(input_f)
```

**C implementation:** [max_pooling.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-25)

Source: [functions.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-392) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-393) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:393 (nnabla_c_runtime: allocate_max_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-393) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_8b02b6363d60098f"></a>
## `allocate_maximum2_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_maximum2_local_context`](../ml.lm2#L2526):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Maximum2

</details>

**C implementation:** [maximum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-26)

Source: [maximum2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-25) · [functions.h:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1698) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1704) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1704 (nnabla_c_runtime: allocate_maximum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1704) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5518bb03eb4b9013"></a>
## `allocate_maximum_scalar_local_context`

Allocate MaximumScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_maximum_scalar_local_context`](../ml.lm2#L2532):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MaximumScalar

</details>

**C implementation:** [maximum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-26)

Source: [maximum_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-25) · [functions.h:1741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1741) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1742) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1742 (nnabla_c_runtime: allocate_maximum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1742) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_83381025bcfbee43"></a>
## `allocate_mean_subtraction_local_context`

Allocate MeanSubtraction local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mean_subtraction_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_mean_subtraction_local_context`](../ml.lm2#L2538):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MeanSubtraction

</details>

**C implementation:** [mean_subtraction.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-28)

Source: [mean_subtraction.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-27) · [functions.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1157) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1158) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1158 (nnabla_c_runtime: allocate_mean_subtraction_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1158) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_09ed25762606e064"></a>
## `allocate_minimum2_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_minimum2_local_context`](../ml.lm2#L2544):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Minimum2

</details>

**C implementation:** [minimum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-26)

Source: [minimum2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-25) · [functions.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1685) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1691) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1691 (nnabla_c_runtime: allocate_minimum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1691) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d6f7942b84dfb584"></a>
## `allocate_minimum_scalar_local_context`

Allocate MinimumScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_minimum_scalar_local_context`](../ml.lm2#L2550):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MinimumScalar

</details>

**C implementation:** [minimum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-26)

Source: [minimum_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-25) · [functions.h:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1722) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1723) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1723 (nnabla_c_runtime: allocate_minimum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1723) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_a07566dda4c12aa2"></a>
## `allocate_mul2_local_context`

Allocate Mul2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_mul2_local_context`](../ml.lm2#L2556):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Mul2

</details>

**C implementation:** [mul2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-29)

Source: [mul2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-28) · [functions.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1484) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1485) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1485 (nnabla_c_runtime: allocate_mul2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1485) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_123240844b994c0c"></a>
## `allocate_mul_scalar_local_context`

Allocate MulScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_mul_scalar_local_context`](../ml.lm2#L2562):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

MulScalar

</details>

**C implementation:** [mul_scalar.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-28)

Source: [mul_scalar.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-27) · [functions.h:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1575) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1576) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1576 (nnabla_c_runtime: allocate_mul_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1576) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5494789656642022"></a>
## `allocate_pad_local_context`

Allocate Pad local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pad_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_pad_local_context`](../ml.lm2#L2568):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pad_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Pad

</details>

**C implementation:** [pad.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-40)

Source: [pad.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-39) · [functions.h:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2600) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2601) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2601 (nnabla_c_runtime: allocate_pad_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2601) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1023a08d5cc1ee44"></a>
## `allocate_pow2_local_context`

Allocate Pow2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_pow2_local_context`](../ml.lm2#L2574):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Pow2

</details>

**C implementation:** [pow2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-26)

Source: [pow2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-25) · [functions.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1535) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1536) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1536 (nnabla_c_runtime: allocate_pow2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1536) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_3198bc7f2fe9668a"></a>
## `allocate_pow_scalar_local_context`

Allocate PowScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_pow_scalar_local_context`](../ml.lm2#L2580):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

PowScalar

</details>

**C implementation:** [pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-26)

Source: [pow_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-25) · [functions.h:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1595) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1596) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1596 (nnabla_c_runtime: allocate_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1596) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ffb17441094d1876"></a>
## `allocate_prelu_local_context`

Allocate PReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_prelu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_prelu_local_context`](../ml.lm2#L2586):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_prelu_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

PRelu

</details>

**C implementation:** [prelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-39)

Source: [prelu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-38) · [functions.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-727) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-728) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:728 (nnabla_c_runtime: allocate_prelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-728) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d98103235d3fe925"></a>
## `allocate_r_div_scalar_local_context`

Allocate RDivScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_div_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_r_div_scalar_local_context`](../ml.lm2#L2592):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

RDivScalar

</details>

**C implementation:** [r_div_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-26)

Source: [r_div_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-25) · [functions.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1633) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1634) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1634 (nnabla_c_runtime: allocate_r_div_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1634) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_00f287e4c6a37d88"></a>
## `allocate_r_pow_scalar_local_context`

Allocate RPowScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_pow_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_r_pow_scalar_local_context`](../ml.lm2#L2598):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

RPowScalar

</details>

**C implementation:** [r_pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-26)

Source: [r_pow_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-25) · [functions.h:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1652) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1653) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1653 (nnabla_c_runtime: allocate_r_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1653) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_f6199dd4e96cd374"></a>
## `allocate_r_sub_scalar_local_context`

Allocate RSubScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_sub_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_r_sub_scalar_local_context`](../ml.lm2#L2604):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

RSubScalar

</details>

**C implementation:** [r_sub_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-26)

Source: [r_sub_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-25) · [functions.h:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1614) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1615) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1615 (nnabla_c_runtime: allocate_r_sub_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1615) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_59c8d73901f148d4"></a>
## `allocate_relu_local_context`

Allocate ReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_relu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_relu_local_context`](../ml.lm2#L2610):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_relu_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Relu

</details>

**C implementation:** [relu.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-41)

Source: [relu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-40) · [functions.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-572) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-573) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:573 (nnabla_c_runtime: allocate_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-573) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7a936bd22f3e9ffe"></a>
## `allocate_reshape_local_context`

Allocate Reshape local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_reshape_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_reshape_local_context`](../ml.lm2#L2616):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_reshape_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Reshape

</details>

**C implementation:** [reshape.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-38)

Source: [reshape.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-37) · [functions.h:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2783) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2784) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2784 (nnabla_c_runtime: allocate_reshape_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2784) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d0aaf1cdda55847f"></a>
## `allocate_round_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_round_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_round_local_context`](../ml.lm2#L2622):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_round_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Round

</details>

**C implementation:** [round.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-37)

Source: [round.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-36) · [functions.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2287) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2293) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2293 (nnabla_c_runtime: allocate_round_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2293) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_cf88b6116eb48b2e"></a>
## `allocate_selu_local_context`

Allocate SELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_selu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_selu_local_context`](../ml.lm2#L2628):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_selu_local_context(input_f)
```

**C implementation:** [selu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-26)

Source: [functions.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-669) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-670) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:670 (nnabla_c_runtime: allocate_selu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-670) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_65b0fe3483d46ad5"></a>
## `allocate_shift_local_context`

Allocate Shift local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_shift_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_shift_local_context`](../ml.lm2#L2634):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_shift_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Shift

</details>

**C implementation:** [shift.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-45)

Source: [shift.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-44) · [functions.h:2741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2741) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2742) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2742 (nnabla_c_runtime: allocate_shift_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2742) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_c73ba4d6c315c569"></a>
## `allocate_sigmoid_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sigmoid_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_sigmoid_local_context`](../ml.lm2#L2640):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

@}

/////////////////////////////////////////////////////////////////////////////

Sigmoid

</details>

**C implementation:** [sigmoid.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-38)

Source: [sigmoid.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-37) · [functions.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-515) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-528) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:528 (nnabla_c_runtime: allocate_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-528) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b54a518fb8afdbd1"></a>
## `allocate_sign_local_context`

Allocate Sign local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sign_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_sign_local_context`](../ml.lm2#L2646):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sign_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Sign

</details>

**C implementation:** [sign.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-26)

Source: [sign.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-25) · [functions.h:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1677) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1678) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1678 (nnabla_c_runtime: allocate_sign_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1678) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6ed5d0d6d85158e6"></a>
## `allocate_slice_local_context`

Allocate Slice local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_slice_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_slice_local_context`](../ml.lm2#L2652):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_slice_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Slice

</details>

**C implementation:** [slice.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-39)

Source: [slice.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-38) · [functions.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2571) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2572) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2572 (nnabla_c_runtime: allocate_slice_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2572) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_dd58b140fae6efa8"></a>
## `allocate_softmax_local_context`

Allocate Softmax local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_softmax_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_softmax_local_context`](../ml.lm2#L2658):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_softmax_local_context(input_f)
```

**C implementation:** [softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-35)

Source: [functions.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-611) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-612) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:612 (nnabla_c_runtime: allocate_softmax_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-612) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_8d512ac152f0adff"></a>
## `allocate_split_local_context`

Allocate Split local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_split_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_split_local_context`](../ml.lm2#L2664):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_split_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Split

</details>

**C implementation:** [split.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-40)

Source: [split.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-39) · [functions.h:2531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2531) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2532) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2532 (nnabla_c_runtime: allocate_split_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2532) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_161513a1a42f5ec1"></a>
## `allocate_stack_local_context`

Allocate Stack local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_stack_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_stack_local_context`](../ml.lm2#L2670):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_stack_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Stack

</details>

**C implementation:** [stack.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-39)

Source: [stack.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-38) · [functions.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2550) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2551) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2551 (nnabla_c_runtime: allocate_stack_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2551) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_99b20dbb724da28a"></a>
## `allocate_sub2_local_context`

Allocate Sub2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sub2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_sub2_local_context`](../ml.lm2#L2676):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sub2_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Sub2

</details>

**C implementation:** [sub2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-29)

Source: [sub2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-28) · [functions.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1465) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1466) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1466 (nnabla_c_runtime: allocate_sub2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1466) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_bafb130cca2e6e0b"></a>
## `allocate_sum_local_context`

Allocate Sum local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_sum_local_context`](../ml.lm2#L2682):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Sum

</details>

**C implementation:** [sum.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-37)

Source: [sum.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-36) · [functions.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1216) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1217) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1217 (nnabla_c_runtime: allocate_sum_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1217) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_70a43997e00a24a6"></a>
## `allocate_sum_pooling_local_context`

Allocate SumPooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_sum_pooling_local_context`](../ml.lm2#L2688):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(input_f)
```

**C implementation:** [sum_pooling.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-24)

Source: [functions.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-453) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-454) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:454 (nnabla_c_runtime: allocate_sum_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-454) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_aaae92efb48a9079"></a>
## `allocate_swish_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_swish_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_swish_local_context`](../ml.lm2#L2694):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_swish_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Swish

</details>

**C implementation:** [swish.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-38)

Source: [swish.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-37) · [functions.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-535) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-541) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:541 (nnabla_c_runtime: allocate_swish_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-541) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_43c5d4ac7645850c"></a>
## `allocate_tanh_local_context`

@}

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_tanh_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_tanh_local_context`](../ml.lm2#L2700):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_tanh_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Tanh

</details>

**C implementation:** [tanh.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-38)

Source: [tanh.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-37) · [functions.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-548) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-554) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:554 (nnabla_c_runtime: allocate_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-554) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_840f13c0dc093370"></a>
## `allocate_transpose_local_context`

Allocate Transpose local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_transpose_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_transpose_local_context`](../ml.lm2#L2706):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_transpose_local_context(input_f)
```

<details>
<summary>Details from the library documentation</summary>

Transpose

</details>

**C implementation:** [transpose.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-41)

Source: [transpose.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-40) · [functions.h:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2619) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2620) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2620 (nnabla_c_runtime: allocate_transpose_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2620) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1fd3b66a0b72e0d0"></a>
## `allocate_unpooling_local_context`

Allocate Unpooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t allocate_unpooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`allocate_unpooling_local_context`](../ml.lm2#L2712):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_unpooling_local_context(input_f)
```

**C implementation:** [unpooling.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-39)

Source: [functions.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-473) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-474) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:474 (nnabla_c_runtime: allocate_unpooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-474) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7086e769364ea4bd"></a>
## `exec_abs`

Exec Abs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_abs ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_abs`](../ml.lm2#L2718):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_abs(input_f)
```

<a id="worked-capi_7086e769364ea4bd"></a>
**LMX example · `exec_abs`**

Call `exec_abs` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_abs(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [abs.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-82)

Source: [functions.h:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2226) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2227) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2227 (nnabla_c_runtime: exec_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2227) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_282e273706882684"></a>
## `exec_add2`

Exec Add2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_add2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_add2`](../ml.lm2#L2724):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add2(input_f)
```

**C implementation:** [add2.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-80)

Source: [functions.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1420) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1421) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1421 (nnabla_c_runtime: exec_add2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1421) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1def07b87fadd859"></a>
## `exec_add_scalar`

Exec AddScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_add_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_add_scalar`](../ml.lm2#L2730):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add_scalar(input_f)
```

**C implementation:** [add_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-69)

Source: [functions.h:1561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1561) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1562) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1562 (nnabla_c_runtime: exec_add_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1562) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_0a5ae4b46a0a9063"></a>
## `exec_affine`

Exec Affine

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_affine ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_affine`](../ml.lm2#L2736):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_affine(input_f)
```

**C implementation:** [affine.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-119)

Source: [functions.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-112) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-113) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:113 (nnabla_c_runtime: exec_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-113) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1c74c741a4cf3ecb"></a>
## `exec_average_pooling`

Exec AveragePooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_average_pooling ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_average_pooling`](../ml.lm2#L2742):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_average_pooling(input_f)
```

**C implementation:** [average_pooling.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-41)

Source: [functions.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-422) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-423) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:423 (nnabla_c_runtime: exec_average_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-423) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1af3c3f7fbccb42f"></a>
## `exec_batch_matmul`

Exec BatchMatmul

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_matmul ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_batch_matmul`](../ml.lm2#L2748):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_matmul(input_f)
```

<a id="worked-capi_1af3c3f7fbccb42f"></a>
**LMX example · `exec_batch_matmul`**

Call `exec_batch_matmul` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_batch_matmul(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [batch_matmul.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-142)

Source: [functions.h:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2285) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2286) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2286 (nnabla_c_runtime: exec_batch_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2286) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1c38ae42c07e6d5a"></a>
## `exec_batch_normalization`

Exec BatchNormalization

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_normalization ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_batch_normalization`](../ml.lm2#L2754):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_normalization(input_f)
```

<a id="worked-capi_1c38ae42c07e6d5a"></a>
**LMX example · `exec_batch_normalization`**

Call `exec_batch_normalization` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_batch_normalization(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [batch_normalization.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-191)

Source: [functions.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-931) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-932) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:932 (nnabla_c_runtime: exec_batch_normalization)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-932) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_c7ea6674a7229b3b"></a>
## `exec_binary_connect_affine`

Exec BinaryConnectAffine

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_affine ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_connect_affine`](../ml.lm2#L2760):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_affine(input_f)
```

**C implementation:** [binary_connect_affine.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-101)

Source: [functions.h:3973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3973) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3974) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3974 (nnabla_c_runtime: exec_binary_connect_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3974) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_db6daca4fa240ad8"></a>
## `exec_binary_connect_convolution`

Exec BinaryConnectConvolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_convolution ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_connect_convolution`](../ml.lm2#L2766):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_convolution(input_f)
```

**C implementation:** [binary_connect_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-58)

Source: [functions.h:3999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3999) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4000) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4000 (nnabla_c_runtime: exec_binary_connect_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4000) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_c87603918a2192b3"></a>
## `exec_binary_sigmoid`

Exec BinarySigmoid

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_sigmoid ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_sigmoid`](../ml.lm2#L2772):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_sigmoid(input_f)
```

**C implementation:** [binary_sigmoid.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-76)

Source: [functions.h:3939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3939) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3940) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3940 (nnabla_c_runtime: exec_binary_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3940) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_80ac6c33a35b36e1"></a>
## `exec_binary_tanh`

Exec BinaryTanh

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_tanh ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_tanh`](../ml.lm2#L2778):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_tanh(input_f)
```

**C implementation:** [binary_tanh.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-76)

Source: [functions.h:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3952) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3953) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3953 (nnabla_c_runtime: exec_binary_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3953) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e7e3a6fbbb715b27"></a>
## `exec_binary_weight_affine`

Exec BinaryWeightAffine

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_affine ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_weight_affine`](../ml.lm2#L2784):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_affine(input_f)
```

**C implementation:** [binary_weight_affine.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-103)

Source: [functions.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4020) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4021) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4021 (nnabla_c_runtime: exec_binary_weight_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4021) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e9f270b5743180a7"></a>
## `exec_binary_weight_convolution`

Exec BinaryWeightConvolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_convolution ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_binary_weight_convolution`](../ml.lm2#L2790):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_convolution(input_f)
```

**C implementation:** [binary_weight_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-58)

Source: [functions.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4046) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4047) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4047 (nnabla_c_runtime: exec_binary_weight_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4047) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b3f07a8d2e83b1a3"></a>
## `exec_celu`

Exec CELU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_celu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_celu`](../ml.lm2#L2796):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_celu(input_f)
```

<details>
<summary>Details from the library documentation</summary>

https://arxiv.org/pdf/1603.05201.pdf
Definition 2.1. CReLU activation, denoted by ρc : R →R2
,* is defined as follows: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

</details>

**C implementation:** [celu.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-93)

Source: [celu.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-88) · [functions.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-714) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-715) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:715 (nnabla_c_runtime: exec_celu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-715) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7cc570286eb08c33"></a>
## `exec_concatenate`

Exec Concatenate

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_concatenate ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_concatenate`](../ml.lm2#L2802):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_concatenate(input_f)
```

**C implementation:** [concatenate.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-96)

Source: [functions.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2518) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2519) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2519 (nnabla_c_runtime: exec_concatenate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2519) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_02ccca4aec0d4641"></a>
## `exec_convolution`

Exec Convolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_convolution ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_convolution`](../ml.lm2#L2808):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_convolution(input_f)
```

**C implementation:** [convolution_float.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution_float.c&lang=en#line-143)

Source: [functions.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-210) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-211) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:211 (nnabla_c_runtime: exec_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-211) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_aeb08e320766394f"></a>
## `exec_crelu`

Exec CReLU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_crelu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_crelu`](../ml.lm2#L2814):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_crelu(input_f)
```

<details>
<summary>Details from the library documentation</summary>

https://arxiv.org/pdf/1603.05201.pdf
Definition 2.1. CReLU activation, denoted by ρc : R →R2
,* is defined as follows: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

</details>

**C implementation:** [crelu.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-94)

Source: [crelu.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-89) · [functions.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-694) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-695) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:695 (nnabla_c_runtime: exec_crelu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-695) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_22428a19631acee5"></a>
## `exec_deconvolution`

Exec Deconvolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_deconvolution ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_deconvolution`](../ml.lm2#L2820):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_deconvolution(input_f)
```

**C implementation:** [deconvolution.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-133)

Source: [functions.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-309) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-310) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:310 (nnabla_c_runtime: exec_deconvolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-310) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_f4615defc46f9b8a"></a>
## `exec_depthwise_convolution`

Exec DepthwiseConvolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_depthwise_convolution ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_depthwise_convolution`](../ml.lm2#L2826):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(input_f)
```

<a id="worked-capi_f4615defc46f9b8a"></a>
**LMX example · `exec_depthwise_convolution`**

Call `exec_depthwise_convolution` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-81) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-224)

Source: [functions.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-284) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-285) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:285 (nnabla_c_runtime: exec_depthwise_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-285) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_449b35d5af6a5bfa"></a>
## `exec_div2`

Exec Div2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_div2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_div2`](../ml.lm2#L2832):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_div2(input_f)
```

**C implementation:** [div2.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-78)

Source: [functions.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1522) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1523) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1523 (nnabla_c_runtime: exec_div2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1523) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_f861907d1a7d3a43"></a>
## `exec_dropout`

Exec Dropout

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_dropout ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_dropout`](../ml.lm2#L2838):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_dropout(input_f)
```

**C implementation:** [dropout.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-76)

Source: [functions.h:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3353) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3354) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3354 (nnabla_c_runtime: exec_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3354) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_553420b88ae17257"></a>
## `exec_elu`

Exec ELU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_elu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_elu`](../ml.lm2#L2844):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_elu(input_f)
```

<a id="worked-capi_553420b88ae17257"></a>
**LMX example · `exec_elu`**

Call `exec_elu` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_elu(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [elu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-45)

Source: [functions.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-655) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-656) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:656 (nnabla_c_runtime: exec_elu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-656) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ced020ad915caba8"></a>
## `exec_exp`

Exec Exp

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_exp ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_exp`](../ml.lm2#L2850):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_exp(input_f)
```

**C implementation:** [exp.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-81)

Source: [functions.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2239) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2240) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2240 (nnabla_c_runtime: exec_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2240) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_aef941bbf596908e"></a>
## `exec_flip`

Exec Flip

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_flip ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_flip`](../ml.lm2#L2856):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_flip(input_f)
```

**C implementation:** [flip.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-83)

Source: [functions.h:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2720) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2721) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2721 (nnabla_c_runtime: exec_flip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2721) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_3028934063a2c1c5"></a>
## `exec_identity`

Exec Identity

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_identity ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_identity`](../ml.lm2#L2862):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_identity(input_f)
```

**C implementation:** [identity.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-75)

Source: [functions.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2265) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2266) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2266 (nnabla_c_runtime: exec_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2266) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1f267960f1fa1ea8"></a>
## `exec_leaky_relu`

Exec LeakyReLU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_leaky_relu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_leaky_relu`](../ml.lm2#L2868):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_leaky_relu(input_f)
```

**C implementation:** [leakyrelu.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-62)

Source: [functions.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-598) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-599) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:599 (nnabla_c_runtime: exec_leaky_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-599) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_23fbc208d4c2274d"></a>
## `exec_log`

Exec Log

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_log ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_log`](../ml.lm2#L2874):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_log(input_f)
```

**C implementation:** [log.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-80)

Source: [functions.h:2252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2252) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2253) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2253 (nnabla_c_runtime: exec_log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2253) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5e1738fc705217f3"></a>
## `exec_matrix_diag`

Exec MatrixDiag

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_matrix_diag`](../ml.lm2#L2880):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag(input_f)
```

**C implementation:** [matrix_diag.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-82)

Source: [functions.h:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2822) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2823) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2823 (nnabla_c_runtime: exec_matrix_diag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2823) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_426f22462c2d059c"></a>
## `exec_matrix_diag_part`

Exec MatrixDiagPart

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag_part ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_matrix_diag_part`](../ml.lm2#L2886):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag_part(input_f)
```

**C implementation:** [matrix_diag_part.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-82)

Source: [functions.h:2835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2835) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2836) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2836 (nnabla_c_runtime: exec_matrix_diag_part)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2836) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b530a8ad3d9cbf62"></a>
## `exec_max_pooling`

Exec MaxPooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_max_pooling ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_max_pooling`](../ml.lm2#L2892):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_max_pooling(input_f)
```

**C implementation:** [max_pooling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-43)

Source: [functions.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-398) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-399) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:399 (nnabla_c_runtime: exec_max_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-399) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_83ed4eaf01ca6c88"></a>
## `exec_maximum2`

Exec Maximum2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_maximum2`](../ml.lm2#L2898):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum2(input_f)
```

**C implementation:** [maximum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-58)

Source: [functions.h:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1709) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1710) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1710 (nnabla_c_runtime: exec_maximum2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1710) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_734d8e4cf305d6a9"></a>
## `exec_maximum_scalar`

Exec MaximumScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_maximum_scalar`](../ml.lm2#L2904):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum_scalar(input_f)
```

**C implementation:** [maximum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-56)

Source: [functions.h:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1747) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1748) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1748 (nnabla_c_runtime: exec_maximum_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1748) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b63a70e5b2148838"></a>
## `exec_mean_subtraction`

Exec MeanSubtraction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_mean_subtraction ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_mean_subtraction`](../ml.lm2#L2910):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(input_f)
```

<a id="worked-capi_b63a70e5b2148838"></a>
**LMX example · `exec_mean_subtraction`**

Call `exec_mean_subtraction` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

<details>
<summary>Details from the library documentation</summary>

ctx->update_running_mean is omitted, since in inferring time,
we do not update running mean any more.

</details>

**C implementation:** [mean_subtraction.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-62)

Source: [mean_subtraction.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-58) · [functions.h:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1163) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1164) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1164 (nnabla_c_runtime: exec_mean_subtraction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1164) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9bd220bceeb570ba"></a>
## `exec_minimum2`

Exec Minimum2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_minimum2`](../ml.lm2#L2916):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum2(input_f)
```

**C implementation:** [minimum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-58)

Source: [functions.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1696) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1697) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1697 (nnabla_c_runtime: exec_minimum2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1697) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_eb5e6aa8b44ec3c5"></a>
## `exec_minimum_scalar`

Exec MinimumScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_minimum_scalar`](../ml.lm2#L2922):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum_scalar(input_f)
```

**C implementation:** [minimum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-56)

Source: [functions.h:1728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1728) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1729) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1729 (nnabla_c_runtime: exec_minimum_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1729) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1d897cd503289f85"></a>
## `exec_mul2`

Exec Mul2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_mul2`](../ml.lm2#L2928):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul2(input_f)
```

**C implementation:** [mul2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-79)

Source: [functions.h:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1490) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1491) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1491 (nnabla_c_runtime: exec_mul2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1491) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_bdc2e9efd03a3ebf"></a>
## `exec_mul_scalar`

Exec MulScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_mul_scalar`](../ml.lm2#L2934):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul_scalar(input_f)
```

**C implementation:** [mul_scalar.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-74)

Source: [functions.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1581) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1582) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1582 (nnabla_c_runtime: exec_mul_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1582) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_4d1bf3072e26bec3"></a>
## `exec_pad`

Exec Pad

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_pad ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_pad`](../ml.lm2#L2940):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pad(input_f)
```

<a id="worked-capi_4d1bf3072e26bec3"></a>
**LMX example · `exec_pad`**

Call `exec_pad` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_pad(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [pad.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-108)

Source: [functions.h:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2606) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2607) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2607 (nnabla_c_runtime: exec_pad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2607) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_698f22ad4c64d7a4"></a>
## `exec_pow2`

Exec Pow2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_pow2`](../ml.lm2#L2946):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow2(input_f)
```

**C implementation:** [pow2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-58)

Source: [functions.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1541) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1542) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1542 (nnabla_c_runtime: exec_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1542) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9f37e5d84d429d91"></a>
## `exec_pow_scalar`

Exec PowScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_pow_scalar`](../ml.lm2#L2952):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow_scalar(input_f)
```

**C implementation:** [pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-56)

Source: [functions.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1601) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1602) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1602 (nnabla_c_runtime: exec_pow_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1602) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e270ea391425ce7e"></a>
## `exec_prelu`

Exec PReLU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_prelu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_prelu`](../ml.lm2#L2958):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_prelu(input_f)
```

**C implementation:** [prelu.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-86)

Source: [functions.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-733) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-734) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:734 (nnabla_c_runtime: exec_prelu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-734) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_63a0453383b93ed3"></a>
## `exec_r_div_scalar`

Exec RDivScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_div_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_r_div_scalar`](../ml.lm2#L2964):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_div_scalar(input_f)
```

**C implementation:** [r_div_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-56)

Source: [functions.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1639) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1640) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1640 (nnabla_c_runtime: exec_r_div_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1640) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6f7712bdf7003dea"></a>
## `exec_r_pow_scalar`

Exec RPowScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_pow_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_r_pow_scalar`](../ml.lm2#L2970):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_pow_scalar(input_f)
```

**C implementation:** [r_pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-56)

Source: [functions.h:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1658) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1659) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1659 (nnabla_c_runtime: exec_r_pow_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1659) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_f4ec30306c760845"></a>
## `exec_r_sub_scalar`

Exec RSubScalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_sub_scalar ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_r_sub_scalar`](../ml.lm2#L2976):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_sub_scalar(input_f)
```

**C implementation:** [r_sub_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-56)

Source: [functions.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1620) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1621) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1621 (nnabla_c_runtime: exec_r_sub_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1621) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_042a9c4f38cc5ef9"></a>
## `exec_relu`

Exec ReLU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_relu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_relu`](../ml.lm2#L2982):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_relu(input_f)
```

<a id="worked-capi_042a9c4f38cc5ef9"></a>
**LMX example · `exec_relu`**

Call `exec_relu` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_relu(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [relu.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-96)

Source: [functions.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-578) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-579) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:579 (nnabla_c_runtime: exec_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-579) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

<a id="scenario-more_science_relu_tensor"></a>
**Applying ReLU to a tensor**

Describe input and output tensors for four values [−2,0,3,−0.5]. ReLU retains positive values and replaces the others with zero.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/nnabla_c_runtime_nnabla_c_runtime.lm2"

ReluTensor:
    return: int
    run:
        [1]int: shape := [4]
        [4]float: values := [-2, 0, 3, -0.5]
        [4]float: result := [0, 0, 0, 0]
        [4]float: expected := [0, 0, 3, 0]
        # Tensor descriptors connect the shapes and storage to this operation.
        NnablaNative\Variable: input
        NnablaNative\Variable: output
        Standard\memset(@input 0 sizeof(input))
        Standard\memset(@output 0 sizeof(output))
        input\shape\size := 1
        input\shape\data := @shape[0]
        input\type := NnablaNative\floatData()
        input\data := @values[0]
        output\shape\size := 1
        output\shape\data := @shape[0]
        output\type := NnablaNative\floatData()
        output\data := @result[0]
        [1]@NnablaNative\Variable: inputs := [@input]
        [1]@NnablaNative\Variable: outputs := [@output]
        NnablaNative\ReluContext: local
        ml\nnabla\nnabla_c_runtime\rt_function_t: operation
        Standard\memset(@local 0 sizeof(local))
        Standard\memset(@operation 0 sizeof(operation))
        operation\num_of_inputs := 1
        operation\inputs := @inputs[0]
        operation\num_of_outputs := 1
        operation\outputs := @outputs[0]
        operation\local_context := @local
        Standard\assert(ml\nnabla\allocate_relu_local_context(@operation) = NnablaNative\success())
        Standard\assert(ml\nnabla\exec_relu(@operation) = NnablaNative\success())
        int: i := 0
        while: i < 4
            Standard\assert(result[i] = expected[i])
            i := i + 1
        Standard\assert(ml\nnabla\free_relu_local_context(@operation) = NnablaNative\success())
        Standard\puts("NNabla ReLU = [0, 0, 3, 0]")
        return: 0
```

The result is [0,0,3,0]. Check preparation, execution, and local-context cleanup statuses; the buffers themselves belong to the caller.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.lm3&lang=en&ref=main#line-1)


<a id="method-capi_8c37f9962ab6d4f4"></a>
## `exec_reshape`

Exec Reshape

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_reshape ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_reshape`](../ml.lm2#L2988):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_reshape(input_f)
```

**C implementation:** [reshape.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-89)

Source: [functions.h:2789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2789) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2790) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2790 (nnabla_c_runtime: exec_reshape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2790) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_cddc7b815cbc124f"></a>
## `exec_round`

Exec Round

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_round ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_round`](../ml.lm2#L2994):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_round(input_f)
```

**C implementation:** [round.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-80)

Source: [functions.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2298) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2299) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2299 (nnabla_c_runtime: exec_round)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2299) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6ed9bef827618b00"></a>
## `exec_selu`

Exec SELU

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_selu ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_selu`](../ml.lm2#L3000):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_selu(input_f)
```

**C implementation:** [selu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-45)

Source: [functions.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-675) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-676) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:676 (nnabla_c_runtime: exec_selu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-676) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_04792bd241baacfe"></a>
## `exec_shift`

Exec Shift

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_shift ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_shift`](../ml.lm2#L3006):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_shift(input_f)
```

**C implementation:** [shift.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-118)

Source: [functions.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2747) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2748) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2748 (nnabla_c_runtime: exec_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2748) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6930e6513f04ad28"></a>
## `exec_sigmoid`

Exec Sigmoid

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_sigmoid ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_sigmoid`](../ml.lm2#L3012):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sigmoid(input_f)
```

**C implementation:** [sigmoid.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-83)

Source: [functions.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-533) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-534) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:534 (nnabla_c_runtime: exec_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-534) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6c991cfae0edf4e1"></a>
## `exec_sign`

Exec Sign

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_sign ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_sign`](../ml.lm2#L3018):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sign(input_f)
```

**C implementation:** [sign.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-45)

Source: [functions.h:1683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1683) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1684) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1684 (nnabla_c_runtime: exec_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1684) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_8b99bffc782babe6"></a>
## `exec_slice`

Exec Slice

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_slice ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_slice`](../ml.lm2#L3024):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_slice(input_f)
```

<a id="worked-capi_8b99bffc782babe6"></a>
**LMX example · `exec_slice`**

Call `exec_slice` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_slice(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [slice.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-106)

Source: [functions.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2577) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2578) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2578 (nnabla_c_runtime: exec_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2578) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_37a9350ce8f5a4e4"></a>
## `exec_softmax`

Exec Softmax

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_softmax ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_softmax`](../ml.lm2#L3030):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_softmax(input_f)
```

<a id="worked-capi_37a9350ce8f5a4e4"></a>
**LMX example · `exec_softmax`**

Call `exec_softmax` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_softmax(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [softmax.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-79)

Source: [functions.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-617) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-618) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:618 (nnabla_c_runtime: exec_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-618) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_24f46ad650854baa"></a>
## `exec_split`

Exec Split

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_split ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_split`](../ml.lm2#L3036):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_split(input_f)
```

**C implementation:** [split.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-81)

Source: [functions.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2537) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2538) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2538 (nnabla_c_runtime: exec_split)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2538) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_a684a1779518f0ae"></a>
## `exec_stack`

Exec Stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_stack ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_stack`](../ml.lm2#L3042):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_stack(input_f)
```

**C implementation:** [stack.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-78)

Source: [functions.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2556) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2557) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2557 (nnabla_c_runtime: exec_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2557) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9feffe6a98ea6562"></a>
## `exec_sub2`

Exec Sub2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_sub2 ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_sub2`](../ml.lm2#L3048):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sub2(input_f)
```

**C implementation:** [sub2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-79)

Source: [functions.h:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1471) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1472) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1472 (nnabla_c_runtime: exec_sub2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1472) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_a05a946e247687a2"></a>
## `exec_sum`

Exec Sum

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_sum`](../ml.lm2#L3054):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum(input_f)
```

<a id="worked-capi_a05a946e247687a2"></a>
**LMX example · `exec_sum`**

Call `exec_sum` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_sum(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [sum.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-86)

Source: [functions.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1222) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1223) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1223 (nnabla_c_runtime: exec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1223) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_db7231f3c9d87072"></a>
## `exec_sum_pooling`

Exec SumPooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum_pooling ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_sum_pooling`](../ml.lm2#L3060):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum_pooling(input_f)
```

**C implementation:** [sum_pooling.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-42)

Source: [functions.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-459) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-460) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:460 (nnabla_c_runtime: exec_sum_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-460) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1604ca3d7fa0b3d0"></a>
## `exec_swish`

Exec Swish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_swish ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_swish`](../ml.lm2#L3066):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_swish(input_f)
```

**C implementation:** [swish.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-82)

Source: [functions.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-546) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-547) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:547 (nnabla_c_runtime: exec_swish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-547) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e39505f7d633c434"></a>
## `exec_tanh`

Exec Tanh

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_tanh ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_tanh`](../ml.lm2#L3072):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_tanh(input_f)
```

**C implementation:** [tanh.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-77)

Source: [functions.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-559) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-560) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:560 (nnabla_c_runtime: exec_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-560) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_0af84a6406c702bd"></a>
## `exec_transpose`

Exec Transpose

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_transpose ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_transpose`](../ml.lm2#L3078):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_transpose(input_f)
```

**C implementation:** [transpose.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-105)

Source: [functions.h:2625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2625) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2626) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2626 (nnabla_c_runtime: exec_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2626) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d9343089e08687dd"></a>
## `exec_unpooling`

Exec Unpooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t exec_unpooling ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`exec_unpooling`](../ml.lm2#L3084):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_unpooling(input_f)
```

**C implementation:** [unpooling.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-190)

Source: [functions.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-479) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-480) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:480 (nnabla_c_runtime: exec_unpooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-480) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_be7be342afc396bc"></a>
## `free_abs_local_context`

Free Abs local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_abs_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_abs_local_context`](../ml.lm2#L3090):**

```lm2
ml\nnabla\nnabla_c_runtime\free_abs_local_context(input_f)
```

**C implementation:** [abs.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-77)

Source: [functions.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2223) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2224) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2224 (nnabla_c_runtime: free_abs_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2224) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ba21cadd59e5b13f"></a>
## `free_add2_local_context`

Free Add2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_add2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_add2_local_context`](../ml.lm2#L3096):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add2_local_context(input_f)
```

**C implementation:** [add2.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-75)

Source: [functions.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1417) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1418) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1418 (nnabla_c_runtime: free_add2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1418) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_87fc70b9849dbe57"></a>
## `free_add_scalar_local_context`

Free AddScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_add_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_add_scalar_local_context`](../ml.lm2#L3102):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add_scalar_local_context(input_f)
```

**C implementation:** [add_scalar.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-64)

Source: [functions.h:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1558) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1559) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1559 (nnabla_c_runtime: free_add_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1559) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e08d11b10c30164e"></a>
## `free_affine_local_context`

Free Affine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_affine_local_context`](../ml.lm2#L3108):**

```lm2
ml\nnabla\nnabla_c_runtime\free_affine_local_context(input_f)
```

**C implementation:** [affine.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-114)

Source: [functions.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-109) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-110) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:110 (nnabla_c_runtime: free_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-110) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_2353530d2f62e9c9"></a>
## `free_average_pooling_local_context`

Free AveragePooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_average_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_average_pooling_local_context`](../ml.lm2#L3114):**

```lm2
ml\nnabla\nnabla_c_runtime\free_average_pooling_local_context(input_f)
```

**C implementation:** [average_pooling.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-34)

Source: [functions.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-419) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-420) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:420 (nnabla_c_runtime: free_average_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-420) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1bfcfd49b8dc2e26"></a>
## `free_batch_matmul_local_context`

Free BatchMatmul local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_matmul_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_batch_matmul_local_context`](../ml.lm2#L3120):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_matmul_local_context(input_f)
```

**C implementation:** [batch_matmul.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-110)

Source: [functions.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2282) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2283) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2283 (nnabla_c_runtime: free_batch_matmul_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2283) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d4d217e33bee609b"></a>
## `free_batch_normalization_local_context`

Free BatchNormalization local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_normalization_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_batch_normalization_local_context`](../ml.lm2#L3126):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_normalization_local_context(input_f)
```

**C implementation:** [batch_normalization.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-94)

Source: [functions.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-928) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-929) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:929 (nnabla_c_runtime: free_batch_normalization_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-929) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ab8a604b82a2efcc"></a>
## `free_binary_connect_affine_local_context`

Free BinaryConnectAffine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_connect_affine_local_context`](../ml.lm2#L3132):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(input_f)
```

**C implementation:** [binary_connect_affine.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-95)

Source: [functions.h:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3970) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3971) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3971 (nnabla_c_runtime: free_binary_connect_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3971) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_f026de18208aed2d"></a>
## `free_binary_connect_convolution_local_context`

Free BinaryConnectConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_connect_convolution_local_context`](../ml.lm2#L3138):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(input_f)
```

**C implementation:** [binary_connect_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-53)

Source: [functions.h:3995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3995) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3997) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3997 (nnabla_c_runtime: free_binary_connect_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3997) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1f2865b968cc3bee"></a>
## `free_binary_sigmoid_local_context`

Free BinarySigmoid local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_sigmoid_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_sigmoid_local_context`](../ml.lm2#L3144):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(input_f)
```

**C implementation:** [binary_sigmoid.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-71)

Source: [functions.h:3936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3936) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3937) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3937 (nnabla_c_runtime: free_binary_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3937) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5ecad27a81a689f9"></a>
## `free_binary_tanh_local_context`

Free BinaryTanh local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_tanh_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_tanh_local_context`](../ml.lm2#L3150):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_tanh_local_context(input_f)
```

**C implementation:** [binary_tanh.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-71)

Source: [functions.h:3949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3949) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3950) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3950 (nnabla_c_runtime: free_binary_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3950) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ed052ea6117ec483"></a>
## `free_binary_weight_affine_local_context`

Free BinaryWeightAffine local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_affine_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_weight_affine_local_context`](../ml.lm2#L3156):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(input_f)
```

**C implementation:** [binary_weight_affine.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-97)

Source: [functions.h:4017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4017) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4018) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4018 (nnabla_c_runtime: free_binary_weight_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4018) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_4b3d2f16b774a84b"></a>
## `free_binary_weight_convolution_local_context`

Free BinaryWeightConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_binary_weight_convolution_local_context`](../ml.lm2#L3162):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(input_f)
```

**C implementation:** [binary_weight_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-53)

Source: [functions.h:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4042) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4044) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:4044 (nnabla_c_runtime: free_binary_weight_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-4044) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_aa7c9fe455e88bd6"></a>
## `free_celu_local_context`

Free CELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_celu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_celu_local_context`](../ml.lm2#L3168):**

```lm2
ml\nnabla\nnabla_c_runtime\free_celu_local_context(input_f)
```

**C implementation:** [celu.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-79)

Source: [functions.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-711) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-712) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:712 (nnabla_c_runtime: free_celu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-712) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_540975d1520f0e66"></a>
## `free_concatenate_local_context`

Free Concatenate local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_concatenate_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_concatenate_local_context`](../ml.lm2#L3174):**

```lm2
ml\nnabla\nnabla_c_runtime\free_concatenate_local_context(input_f)
```

**C implementation:** [concatenate.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-83)

Source: [functions.h:2515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2515) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2516) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2516 (nnabla_c_runtime: free_concatenate_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2516) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_9d2e1539bfc71796"></a>
## `free_convolution_local_context`

Free Convolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_convolution_local_context`](../ml.lm2#L3180):**

```lm2
ml\nnabla\nnabla_c_runtime\free_convolution_local_context(input_f)
```

**C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/convolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-52) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-99)

Source: [functions.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-207) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-208) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:208 (nnabla_c_runtime: free_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-208) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_0aea2e13a9fc07a1"></a>
## `free_crelu_local_context`

Free CReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_crelu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_crelu_local_context`](../ml.lm2#L3186):**

```lm2
ml\nnabla\nnabla_c_runtime\free_crelu_local_context(input_f)
```

**C implementation:** [crelu.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-80)

Source: [functions.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-691) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-692) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:692 (nnabla_c_runtime: free_crelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-692) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_82f07069f2a35148"></a>
## `free_deconvolution_local_context`

Free Deconvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_deconvolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_deconvolution_local_context`](../ml.lm2#L3192):**

```lm2
ml\nnabla\nnabla_c_runtime\free_deconvolution_local_context(input_f)
```

**C implementation:** [deconvolution.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-119)

Source: [functions.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-306) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-307) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:307 (nnabla_c_runtime: free_deconvolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-307) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d8cd9e12b8403932"></a>
## `free_depthwise_convolution_local_context`

Free DepthwiseConvolution local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_depthwise_convolution_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_depthwise_convolution_local_context`](../ml.lm2#L3198):**

```lm2
ml\nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(input_f)
```

**C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-71) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-203)

Source: [functions.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-281) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-282) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:282 (nnabla_c_runtime: free_depthwise_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-282) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5623847fdf52f4e7"></a>
## `free_div2_local_context`

Free Div2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_div2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_div2_local_context`](../ml.lm2#L3204):**

```lm2
ml\nnabla\nnabla_c_runtime\free_div2_local_context(input_f)
```

**C implementation:** [div2.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-73)

Source: [functions.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1519) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1520) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1520 (nnabla_c_runtime: free_div2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1520) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_68eb6829d1eec359"></a>
## `free_dropout_local_context`

Free Dropout local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_dropout_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_dropout_local_context`](../ml.lm2#L3210):**

```lm2
ml\nnabla\nnabla_c_runtime\free_dropout_local_context(input_f)
```

**C implementation:** [dropout.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-71)

Source: [functions.h:3350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3350) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3351) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:3351 (nnabla_c_runtime: free_dropout_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-3351) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_870ffe1ed0e4599d"></a>
## `free_elu_local_context`

Free ELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_elu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_elu_local_context`](../ml.lm2#L3216):**

```lm2
ml\nnabla\nnabla_c_runtime\free_elu_local_context(input_f)
```

**C implementation:** [elu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-40)

Source: [functions.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-652) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-653) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:653 (nnabla_c_runtime: free_elu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-653) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d7291963c5aba664"></a>
## `free_exp_local_context`

Free Exp local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_exp_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_exp_local_context`](../ml.lm2#L3222):**

```lm2
ml\nnabla\nnabla_c_runtime\free_exp_local_context(input_f)
```

**C implementation:** [exp.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-76)

Source: [functions.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2236) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2237) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2237 (nnabla_c_runtime: free_exp_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2237) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b4aaf2256969bab9"></a>
## `free_flip_local_context`

Free Flip local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_flip_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_flip_local_context`](../ml.lm2#L3228):**

```lm2
ml\nnabla\nnabla_c_runtime\free_flip_local_context(input_f)
```

<a id="worked-capi_b4aaf2256969bab9"></a>
**LMX example · `free_flip_local_context`**

Call `free_flip_local_context` once and compare the status with the one expected for this case.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\free_flip_local_context(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [flip.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-72)

Source: [functions.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2717) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2718) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2718 (nnabla_c_runtime: free_flip_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2718) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_60ed00a04facc59f"></a>
## `free_identity_local_context`

Free Identity local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_identity_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_identity_local_context`](../ml.lm2#L3234):**

```lm2
ml\nnabla\nnabla_c_runtime\free_identity_local_context(input_f)
```

**C implementation:** [identity.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-70)

Source: [functions.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2262) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2263) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2263 (nnabla_c_runtime: free_identity_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2263) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_5fdf4b1547ba3f2c"></a>
## `free_leaky_relu_local_context`

Free LeakyReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_leaky_relu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_leaky_relu_local_context`](../ml.lm2#L3240):**

```lm2
ml\nnabla\nnabla_c_runtime\free_leaky_relu_local_context(input_f)
```

**C implementation:** [leakyrelu.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-57)

Source: [functions.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-595) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-596) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:596 (nnabla_c_runtime: free_leaky_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-596) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1a15935e408397e4"></a>
## `free_log_local_context`

Free Log local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_log_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_log_local_context`](../ml.lm2#L3246):**

```lm2
ml\nnabla\nnabla_c_runtime\free_log_local_context(input_f)
```

**C implementation:** [log.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-75)

Source: [functions.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2249) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2250) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2250 (nnabla_c_runtime: free_log_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2250) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_8b337257f9077ac3"></a>
## `free_matrix_diag_local_context`

Free MatrixDiag local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_matrix_diag_local_context`](../ml.lm2#L3252):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_local_context(input_f)
```

**C implementation:** [matrix_diag.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-77)

Source: [functions.h:2819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2819) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2820) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2820 (nnabla_c_runtime: free_matrix_diag_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2820) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_ce4854e8aef1266e"></a>
## `free_matrix_diag_part_local_context`

Free MatrixDiagPart local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_part_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_matrix_diag_part_local_context`](../ml.lm2#L3258):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(input_f)
```

**C implementation:** [matrix_diag_part.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-77)

Source: [functions.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2832) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2833) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2833 (nnabla_c_runtime: free_matrix_diag_part_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2833) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7a0cb2c764214d2d"></a>
## `free_max_pooling_local_context`

Free MaxPooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_max_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_max_pooling_local_context`](../ml.lm2#L3264):**

```lm2
ml\nnabla\nnabla_c_runtime\free_max_pooling_local_context(input_f)
```

**C implementation:** [max_pooling.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-36)

Source: [functions.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-395) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-396) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:396 (nnabla_c_runtime: free_max_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-396) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_cf18be5fa3d7e2b9"></a>
## `free_maximum2_local_context`

Free Maximum2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_maximum2_local_context`](../ml.lm2#L3270):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum2_local_context(input_f)
```

**C implementation:** [maximum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-53)

Source: [functions.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1706) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1707) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1707 (nnabla_c_runtime: free_maximum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1707) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_be41390369c3d5c2"></a>
## `free_maximum_scalar_local_context`

Free MaximumScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_maximum_scalar_local_context`](../ml.lm2#L3276):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(input_f)
```

**C implementation:** [maximum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-51)

Source: [functions.h:1744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1744) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1745) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1745 (nnabla_c_runtime: free_maximum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1745) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_700199c3db683cfc"></a>
## `free_mean_subtraction_local_context`

Free MeanSubtraction local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_mean_subtraction_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_mean_subtraction_local_context`](../ml.lm2#L3282):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(input_f)
```

**C implementation:** [mean_subtraction.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-53)

Source: [functions.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1160) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1161) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1161 (nnabla_c_runtime: free_mean_subtraction_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1161) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_1237832555f3b29c"></a>
## `free_minimum2_local_context`

Free Minimum2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_minimum2_local_context`](../ml.lm2#L3288):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum2_local_context(input_f)
```

**C implementation:** [minimum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-53)

Source: [functions.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1693) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1694) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1694 (nnabla_c_runtime: free_minimum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1694) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_839e38b1f7bf17a5"></a>
## `free_minimum_scalar_local_context`

Free MinimumScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_minimum_scalar_local_context`](../ml.lm2#L3294):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(input_f)
```

**C implementation:** [minimum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-51)

Source: [functions.h:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1725) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1726) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1726 (nnabla_c_runtime: free_minimum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1726) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_dd356a151a973a06"></a>
## `free_mul2_local_context`

Free Mul2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_mul2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_mul2_local_context`](../ml.lm2#L3300):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul2_local_context(input_f)
```

**C implementation:** [mul2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-74)

Source: [functions.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1487) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1488) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1488 (nnabla_c_runtime: free_mul2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1488) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_880b35d49d99e501"></a>
## `free_mul_scalar_local_context`

Free MulScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_mul_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_mul_scalar_local_context`](../ml.lm2#L3306):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul_scalar_local_context(input_f)
```

**C implementation:** [mul_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-69)

Source: [functions.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1578) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1579) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1579 (nnabla_c_runtime: free_mul_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1579) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_94f3c3a568f8127f"></a>
## `free_pad_local_context`

Free Pad local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_pad_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_pad_local_context`](../ml.lm2#L3312):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pad_local_context(input_f)
```

**C implementation:** [pad.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-90)

Source: [functions.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2603) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2604) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2604 (nnabla_c_runtime: free_pad_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2604) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_319ff3bef1fe7167"></a>
## `free_pow2_local_context`

Free Pow2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_pow2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_pow2_local_context`](../ml.lm2#L3318):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow2_local_context(input_f)
```

**C implementation:** [pow2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-53)

Source: [functions.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1538) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1539) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1539 (nnabla_c_runtime: free_pow2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1539) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b216e78234a5273e"></a>
## `free_pow_scalar_local_context`

Free PowScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_pow_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_pow_scalar_local_context`](../ml.lm2#L3324):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow_scalar_local_context(input_f)
```

**C implementation:** [pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-51)

Source: [functions.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1598) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1599) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1599 (nnabla_c_runtime: free_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1599) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_af0b10a3866a2e3e"></a>
## `free_prelu_local_context`

Free PReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_prelu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_prelu_local_context`](../ml.lm2#L3330):**

```lm2
ml\nnabla\nnabla_c_runtime\free_prelu_local_context(input_f)
```

**C implementation:** [prelu.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-76)

Source: [functions.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-730) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-731) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:731 (nnabla_c_runtime: free_prelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-731) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_50a3385bcb5319c5"></a>
## `free_r_div_scalar_local_context`

Free RDivScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_r_div_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_r_div_scalar_local_context`](../ml.lm2#L3336):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(input_f)
```

**C implementation:** [r_div_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-51)

Source: [functions.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1636) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1637) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1637 (nnabla_c_runtime: free_r_div_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1637) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_a859cc9c441bafff"></a>
## `free_r_pow_scalar_local_context`

Free RPowScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_r_pow_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_r_pow_scalar_local_context`](../ml.lm2#L3342):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(input_f)
```

**C implementation:** [r_pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-51)

Source: [functions.h:1655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1655) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1656) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1656 (nnabla_c_runtime: free_r_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1656) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_08fad4a89d68eb14"></a>
## `free_r_sub_scalar_local_context`

Free RSubScalar local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_r_sub_scalar_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_r_sub_scalar_local_context`](../ml.lm2#L3348):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(input_f)
```

**C implementation:** [r_sub_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-51)

Source: [functions.h:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1617) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1618) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1618 (nnabla_c_runtime: free_r_sub_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1618) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_4bfb250ef919b4d7"></a>
## `free_relu_local_context`

Free ReLU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_relu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_relu_local_context`](../ml.lm2#L3354):**

```lm2
ml\nnabla\nnabla_c_runtime\free_relu_local_context(input_f)
```

**C implementation:** [relu.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-90)

Source: [functions.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-575) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-576) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: functions.h:576 (nnabla_c_runtime: free_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-576) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_a23c07afc8727176"></a>
## `free_reshape_local_context`

Free Reshape local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_reshape_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_reshape_local_context`](../ml.lm2#L3360):**

```lm2
ml\nnabla\nnabla_c_runtime\free_reshape_local_context(input_f)
```

**C implementation:** [reshape.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-83)

Source: [functions.h:2786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2786) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2787) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2787 (nnabla_c_runtime: free_reshape_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2787) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_bc59c96fa6b796dc"></a>
## `free_round_local_context`

Free Round local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_round_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_round_local_context`](../ml.lm2#L3366):**

```lm2
ml\nnabla\nnabla_c_runtime\free_round_local_context(input_f)
```

**C implementation:** [round.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-75)

Source: [functions.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2295) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2296) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2296 (nnabla_c_runtime: free_round_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2296) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_28ed0a7a4c290114"></a>
## `free_selu_local_context`

Free SELU local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_selu_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_selu_local_context`](../ml.lm2#L3372):**

```lm2
ml\nnabla\nnabla_c_runtime\free_selu_local_context(input_f)
```

**C implementation:** [selu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-40)

Source: [functions.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-672) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-673) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:673 (nnabla_c_runtime: free_selu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-673) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_2c523d04c5c03512"></a>
## `free_shift_local_context`

Free Shift local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_shift_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_shift_local_context`](../ml.lm2#L3378):**

```lm2
ml\nnabla\nnabla_c_runtime\free_shift_local_context(input_f)
```

**C implementation:** [shift.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-102)

Source: [functions.h:2744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2744) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2745) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2745 (nnabla_c_runtime: free_shift_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2745) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_d02eb93e3da8ffd8"></a>
## `free_sigmoid_local_context`

Free Sigmoid local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_sigmoid_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_sigmoid_local_context`](../ml.lm2#L3384):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sigmoid_local_context(input_f)
```

**C implementation:** [sigmoid.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-78)

Source: [functions.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-530) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-531) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:531 (nnabla_c_runtime: free_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-531) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_bda6fc2c0b3374dd"></a>
## `free_sign_local_context`

Free Sign local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_sign_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_sign_local_context`](../ml.lm2#L3390):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sign_local_context(input_f)
```

**C implementation:** [sign.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-40)

Source: [functions.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1680) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1681) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1681 (nnabla_c_runtime: free_sign_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1681) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_2d48eaa9a8a26d7b"></a>
## `free_slice_local_context`

Free Slice local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_slice_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_slice_local_context`](../ml.lm2#L3396):**

```lm2
ml\nnabla\nnabla_c_runtime\free_slice_local_context(input_f)
```

**C implementation:** [slice.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-94)

Source: [functions.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2574) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2575) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2575 (nnabla_c_runtime: free_slice_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2575) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_86062892295d5564"></a>
## `free_softmax_local_context`

Free Softmax local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_softmax_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_softmax_local_context`](../ml.lm2#L3402):**

```lm2
ml\nnabla\nnabla_c_runtime\free_softmax_local_context(input_f)
```

**C implementation:** [softmax.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-73)

Source: [functions.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-614) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-615) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:615 (nnabla_c_runtime: free_softmax_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-615) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_894a4b745a7b23c4"></a>
## `free_split_local_context`

Free Split local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_split_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_split_local_context`](../ml.lm2#L3408):**

```lm2
ml\nnabla\nnabla_c_runtime\free_split_local_context(input_f)
```

**C implementation:** [split.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-73)

Source: [functions.h:2534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2534) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2535) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2535 (nnabla_c_runtime: free_split_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2535) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_b8f18d0f0f8e3606"></a>
## `free_stack_local_context`

Free Stack local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_stack_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_stack_local_context`](../ml.lm2#L3414):**

```lm2
ml\nnabla\nnabla_c_runtime\free_stack_local_context(input_f)
```

**C implementation:** [stack.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-70)

Source: [functions.h:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2553) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2554) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2554 (nnabla_c_runtime: free_stack_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2554) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_e34038c0f71440c6"></a>
## `free_sub2_local_context`

Free Sub2 local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_sub2_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_sub2_local_context`](../ml.lm2#L3420):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sub2_local_context(input_f)
```

**C implementation:** [sub2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-74)

Source: [functions.h:1468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1468) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1469) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1469 (nnabla_c_runtime: free_sub2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1469) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7ef1d0dfc98b3224"></a>
## `free_sum_local_context`

Free Sum local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_sum_local_context`](../ml.lm2#L3426):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_local_context(input_f)
```

**C implementation:** [sum.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-76)

Source: [functions.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1219) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1220) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:1220 (nnabla_c_runtime: free_sum_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-1220) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7742a0cef16ba174"></a>
## `free_sum_pooling_local_context`

Free SumPooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_pooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_sum_pooling_local_context`](../ml.lm2#L3432):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_pooling_local_context(input_f)
```

**C implementation:** [sum_pooling.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-35)

Source: [functions.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-456) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-457) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:457 (nnabla_c_runtime: free_sum_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-457) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_6b507c0e0df03c51"></a>
## `free_swish_local_context`

Free Swish local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_swish_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_swish_local_context`](../ml.lm2#L3438):**

```lm2
ml\nnabla\nnabla_c_runtime\free_swish_local_context(input_f)
```

**C implementation:** [swish.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-77)

Source: [functions.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-543) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-544) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:544 (nnabla_c_runtime: free_swish_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-544) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_7da2eec1b6672d88"></a>
## `free_tanh_local_context`

Free Tanh local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_tanh_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_tanh_local_context`](../ml.lm2#L3444):**

```lm2
ml\nnabla\nnabla_c_runtime\free_tanh_local_context(input_f)
```

**C implementation:** [tanh.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-72)

Source: [functions.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-556) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-557) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:557 (nnabla_c_runtime: free_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-557) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_748c575bd0a6336b"></a>
## `free_transpose_local_context`

Free Transpose local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_transpose_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_transpose_local_context`](../ml.lm2#L3450):**

```lm2
ml\nnabla\nnabla_c_runtime\free_transpose_local_context(input_f)
```

**C implementation:** [transpose.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-92)

Source: [functions.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2622) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:2623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2623) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: functions.h:2623 (nnabla_c_runtime: free_transpose_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-2623) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_399f79d4e4e2fe49"></a>
## `free_unpooling_local_context`

Free Unpooling local context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@rt_function_t` | Neural-network operation instance with its arguments and execution state. † |

**LMX result type:** `rt_function_error_t`.

```c
rt_function_error_t free_unpooling_local_context ( rt_function_t * f )
```

**Native result:** `rt_function_error_t`.

**Call shape [`free_unpooling_local_context`](../ml.lm2#L3456):**

```lm2
ml\nnabla\nnabla_c_runtime\free_unpooling_local_context(input_f)
```

**C implementation:** [unpooling.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-87)

Source: [functions.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-476) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340) · [functions.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-477) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: functions.h:477 (nnabla_c_runtime: free_unpooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=en#line-477) · [LMX adapter: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2340)


<a id="method-capi_8c3c01553218f5c2"></a>
## `lmx_nnabla_initialize_nnb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | NNabla runtime context to initialize from the validated model records. † |
| `data` | `@` | Serialized NNB model bytes inspected for format compatibility and used to initialize the runtime. † |
| `size` | `size_t` | Available size of the serialized NNB model in bytes. † |

**LMX result type:** `int`.

```c
int lmx_nnabla_initialize_nnb ( rt_context_pointer context , void * data , size_t size )
```

**Native result:** `int`.

**Call shape [`lmx_nnabla_initialize_nnb`](../ml.lm2#L2132):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(input_context input_data input_size)
```

**C implementation:** [nnb_checked.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=en#line-126)

Source: [lmx_nnabla_nnb.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=en#line-27) · [LMX adapter: ml.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2122)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_bf6ef0a2670a7b10"></a>
## `lmx_nnabla_validate_nnb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Serialized NNB model bytes inspected for format compatibility and used to initialize the runtime. † |
| `size` | `size_t` | Available size of the serialized NNB model in bytes. † |

**LMX result type:** `int`.

```c
int lmx_nnabla_validate_nnb ( const void * data , size_t size )
```

**Native result:** `int`.

**Call shape [`lmx_nnabla_validate_nnb`](../ml.lm2#L2101):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(input_data input_size)
```

**C implementation:** [nnb_checked.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=en#line-65)

Source: [lmx_nnabla_nnb.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=en#line-26) · [LMX adapter: ml.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2093)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_0cbb6064365e6d3c"></a>
## `rt_add_callback`

Add callback function to runtime context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `type` | `nn_function_type_t` | [in] |
| `allocate_local_context` | `lmx_nnabla_rt_add_callback_allocate_local_context_callback` | [in] |

**LMX result type:** `rt_return_value_t`.

```c
rt_return_value_t rt_add_callback ( rt_context_pointer context , nn_function_type_t type , rt_return_value_t ( * allocate_local_context ) ( nn_network_t * net , void * function_context ) )
```

**Result:** `rt_return_value_t`

**Call shape [`rt_add_callback`](../ml.lm2#L2117):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_add_callback(input_context input_type input_allocate_local_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-44) · [nnabla_c_runtime/src/runtime/runtime.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-74)

Source: [runtime.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-159) · [LMX adapter: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2106) · [runtime.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-164) · [LMX adapter: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:164 (nnabla_c_runtime: rt_add_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-164) · [LMX adapter: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2106)


<a id="method-capi_a053ee6d3dfef8cb"></a>
## `rt_allocate_context`

Create runtime context. In this function only allocates runtime context. You must initialize context with `rt_initialize_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@rt_context_pointer` | [out] Pointer to created context. It must be freed by @ref rt_free_context() |

**LMX result type:** `rt_return_value_t`.

```c
rt_return_value_t rt_allocate_context ( rt_context_pointer * context )
```

**Result:** `rt_return_value_t`

**Call shape [`rt_allocate_context`](../ml.lm2#L2328):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_allocate_context(input_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-30) · [nnabla_c_runtime/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-30)

Source: [runtime.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-151) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320) · [runtime.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-157) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:157 (nnabla_c_runtime: rt_allocate_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-157) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320)


<a id="method-capi_32da5c15bfc12106"></a>
## `rt_c_runtime_version`

return c runtime version string

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * const rt_c_runtime_version ( void )
```

**Native result:** `const char * const`.

**Call shape [`rt_c_runtime_version`](../ml.lm2#L2294):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_c_runtime_version()
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-237) · [nnabla_c_runtime/src/runtime/runtime.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-399)

Source: [runtime.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-316) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288) · [runtime.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-317) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:317 (nnabla_c_runtime: rt_c_runtime_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-317) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)


<a id="method-capi_6fd75676788467ad"></a>
## `rt_forward`

Execute feed forward calculation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**LMX result type:** `rt_return_value_t`.

```c
rt_return_value_t rt_forward ( rt_context_pointer context )
```

**Result:** `rt_return_value_t`

**Call shape [`rt_forward`](../ml.lm2#L3496):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_forward(input_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-226) · [nnabla_c_runtime/src/runtime/runtime.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-373)

Source: [runtime.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-292) · [LMX adapter: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3489) · [runtime.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-295) · [LMX adapter: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3489)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:295 (nnabla_c_runtime: rt_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-295) · [LMX adapter: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3489)


<a id="method-capi_abc7864c9fbe511f"></a>
## `rt_free_context`

Free context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@rt_context_pointer` | [in] |

**LMX result type:** `rt_return_value_t`.

```c
rt_return_value_t rt_free_context ( rt_context_pointer * context )
```

**Result:** `rt_return_value_t`

**Call shape [`rt_free_context`](../ml.lm2#L2335):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_free_context(input_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-161) · [nnabla_c_runtime/src/runtime/runtime.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-248)

Source: [runtime.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-205) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320) · [runtime.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-208) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:208 (nnabla_c_runtime: rt_free_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-208) · [LMX adapter: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2320)


<a id="method-capi_995b1cfa76d1d63b"></a>
## `rt_initialize_context`

Initialize runtime context with parsing `nn_network_t`. Initialize all functions in context and prepare forward calculation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [out] Pointer to created context. It must be freed by @ref rt_free_context() |
| `network` | `@nn_network_t` | [in] |

**LMX result type:** `rt_return_value_t`.

```c
rt_return_value_t rt_initialize_context ( rt_context_pointer context , nn_network_t * network )
```

**Result:** `rt_return_value_t`

**Call shape [`rt_initialize_context`](../ml.lm2#L2147):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_initialize_context(input_context input_network)
```

<details>
<summary>Details from the library documentation</summary>

Callback selection rule.

skinparam monochrome true
start

if (impl <= NN_END_OF_SYSTEM_DEFINED_FUNCTION_IMPLEMENT) then (yes)
if (Found callback->type is same as func->type) then (yes)
:Call user defined allocator;
if (return value == RT_RET_FUNCTION_MATCH) then (yes)
stop
else (no)
:Call default allocator;
stop
endif
else (no)
:Call default allocator;
stop
endif
else (no)
:Call default allocator;
stop
endif

</details>

**C implementation — source variants:** [compat/src/runtime/runtime.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-61) · [nnabla_c_runtime/src/runtime/runtime.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-104)

Source: [runtime.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-169) · [LMX adapter: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2137) · [runtime.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-202) · [LMX adapter: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2137)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:202 (nnabla_c_runtime: rt_initialize_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-202) · [LMX adapter: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2137)


<a id="method-capi_2808dfbd7aa994bd"></a>
## `rt_input_buffer`

Get input buffer at index NOTE: This function may use for debug purpose.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `@`.

```c
void * rt_input_buffer ( rt_context_pointer context , size_t index )
```

**Result:** pointer

**Call shape [`rt_input_buffer`](../ml.lm2#L2198):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_buffer(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-215) · [nnabla_c_runtime/src/runtime/runtime.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-318)

Source: [runtime.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-235) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189) · [runtime.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-240) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:240 (nnabla_c_runtime: rt_input_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-240) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189)


<a id="method-capi_04972c92424587f8"></a>
## `rt_input_dimension`

Get dimension of input data at index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_input_dimension ( rt_context_pointer context , size_t index )
```

**Result:** Dimension size

**Call shape [`rt_input_dimension`](../ml.lm2#L2161):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_dimension(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-211) · [nnabla_c_runtime/src/runtime/runtime.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-307)

Source: [runtime.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-221) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152) · [runtime.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-225) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:225 (nnabla_c_runtime: rt_input_dimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-225) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)


<a id="method-capi_f458dc82f69b2b94"></a>
## `rt_input_shape`

Shape size at shape_index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |
| `shape_index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_input_shape ( rt_context_pointer context , size_t index , size_t shape_index )
```

**Result:** Size

**Call shape [`rt_input_shape`](../ml.lm2#L2245):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_shape(input_context input_index input_shape_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-213) · [nnabla_c_runtime/src/runtime/runtime.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-312)

Source: [runtime.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-227) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234) · [runtime.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-232) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:232 (nnabla_c_runtime: rt_input_shape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-232) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234)


<a id="method-capi_8687f6f531099ef7"></a>
## `rt_input_size`

Size of input data at index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_input_size ( rt_context_pointer context , size_t index )
```

**Result:** Size of data

**Call shape [`rt_input_size`](../ml.lm2#L2169):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_size(input_context input_index)
```

<a id="worked-capi_8687f6f531099ef7"></a>
**LMX example · `rt_input_size`**

Compare the result of `rt_input_size` with a threshold of 16, including the boundary.

```lm2
int: measured := ml\nnabla\nnabla_c_runtime\rt_input_size(context index)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation — source variants:** [compat/src/runtime/runtime.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-209) · [nnabla_c_runtime/src/runtime/runtime.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-293)

Source: [runtime.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-215) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152) · [runtime.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-219) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:219 (nnabla_c_runtime: rt_input_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-219) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)


<a id="method-capi_b5bcd6010ee364d7"></a>
## `rt_input_variable`

Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `@nn_variable_t`.

```c
nn_variable_t * rt_input_variable ( rt_context_pointer context , size_t index )
```

**Result:** pointer to variable description.

**Call shape [`rt_input_variable`](../ml.lm2#L2220):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_variable(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-224) · [nnabla_c_runtime/src/runtime/runtime.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-357)

Source: [runtime.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-274) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210) · [runtime.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-281) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:281 (nnabla_c_runtime: rt_input_variable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-281) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210)


<a id="method-capi_13c3614275336dfe"></a>
## `rt_nnabla_version`

return nnabla version string

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * const rt_nnabla_version ( void )
```

**Native result:** `const char * const`.

**Call shape [`rt_nnabla_version`](../ml.lm2#L2300):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnabla_version()
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-236) · [nnabla_c_runtime/src/runtime/runtime.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-397)

Source: [runtime.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-313) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288) · [runtime.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-314) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:314 (nnabla_c_runtime: rt_nnabla_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-314) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)


<a id="method-capi_bc04d706a56fdb1a"></a>
## `rt_nnb_revision`

return nnb revision

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * const rt_nnb_revision ( void )
```

**Native result:** `const char * const`.

**Call shape [`rt_nnb_revision`](../ml.lm2#L2306):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_revision()
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-242) · [nnabla_c_runtime/src/runtime/runtime.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-403)

Source: [runtime.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-322) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288) · [runtime.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-323) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:323 (nnabla_c_runtime: rt_nnb_revision)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-323) · [LMX adapter: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2288)


<a id="method-capi_ba13fbc7a4db6d45"></a>
## `rt_nnb_version`

return nnb version number

### Arguments

No arguments.

**LMX result type:** `const: int`.

```c
const int rt_nnb_version ( void )
```

**Native result:** `const int`.

**LMX example:**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

Expected result — `3`.

**Call shape [`rt_nnb_version`](../ml.lm2#L2315):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-238) · [nnabla_c_runtime/src/runtime/runtime.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-401)

Source: [runtime.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-319) · [LMX adapter: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2309) · [runtime.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-320) · [LMX adapter: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2309)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:320 (nnabla_c_runtime: rt_nnb_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-320) · [LMX adapter: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2309)


<a id="method-capi_94f0e8bd75b127bf"></a>
## `rt_num_of_input`

Get number of network inputs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**LMX result type:** `int`.

```c
int rt_num_of_input ( rt_context_pointer context )
```

**Result:** Number of inputs

**Call shape [`rt_num_of_input`](../ml.lm2#L3478):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_input(input_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-207) · [nnabla_c_runtime/src/runtime/runtime.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-289)

Source: [runtime.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-210) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471) · [runtime.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-213) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:213 (nnabla_c_runtime: rt_num_of_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-213) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471)


<a id="method-capi_26cec71d738841ee"></a>
## `rt_num_of_output`

Get number of network outputs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**LMX result type:** `int`.

```c
int rt_num_of_output ( rt_context_pointer context )
```

**Result:** Number of outputs

**Call shape [`rt_num_of_output`](../ml.lm2#L3485):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_output(input_context)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-208) · [nnabla_c_runtime/src/runtime/runtime.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-323)

Source: [runtime.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-242) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471) · [runtime.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-245) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:245 (nnabla_c_runtime: rt_num_of_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-245) · [LMX adapter: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-3471)


<a id="method-capi_971e85d3d56dbe3c"></a>
## `rt_output_buffer`

Get output buffer at index NOTE: This function may use for debug purpose.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `@`.

```c
void * rt_output_buffer ( rt_context_pointer context , size_t index )
```

**Result:** pointer

**Call shape [`rt_output_buffer`](../ml.lm2#L2206):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_buffer(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-216) · [nnabla_c_runtime/src/runtime/runtime.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-352)

Source: [runtime.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-267) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189) · [runtime.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-272) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:272 (nnabla_c_runtime: rt_output_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-272) · [LMX adapter: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2189)


<a id="method-capi_a987b954dca43e9b"></a>
## `rt_output_dimension`

Get dimension of output data at index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_output_dimension ( rt_context_pointer context , size_t index )
```

**Result:** Dimension size

**Call shape [`rt_output_dimension`](../ml.lm2#L2177):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_dimension(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-212) · [nnabla_c_runtime/src/runtime/runtime.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-341)

Source: [runtime.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-253) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152) · [runtime.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-257) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:257 (nnabla_c_runtime: rt_output_dimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-257) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)


<a id="method-capi_833c153b1de6df78"></a>
## `rt_output_shape`

Shape size at shape_index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |
| `shape_index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_output_shape ( rt_context_pointer context , size_t index , size_t shape_index )
```

**Result:** Size

**Call shape [`rt_output_shape`](../ml.lm2#L2254):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_shape(input_context input_index input_shape_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-214) · [nnabla_c_runtime/src/runtime/runtime.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-346)

Source: [runtime.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-259) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234) · [runtime.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-264) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:264 (nnabla_c_runtime: rt_output_shape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-264) · [LMX adapter: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2234)


<a id="method-capi_28f5bf46de8a0dfb"></a>
## `rt_output_size`

Size of output data at index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `int`.

```c
int rt_output_size ( rt_context_pointer context , size_t index )
```

**Result:** Size of data

**Call shape [`rt_output_size`](../ml.lm2#L2185):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_size(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-210) · [nnabla_c_runtime/src/runtime/runtime.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-327)

Source: [runtime.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-247) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152) · [runtime.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-251) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:251 (nnabla_c_runtime: rt_output_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-251) · [LMX adapter: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2152)


<a id="method-capi_ca20214b674c778e"></a>
## `rt_output_variable`

Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**LMX result type:** `@nn_variable_t`.

```c
nn_variable_t * rt_output_variable ( rt_context_pointer context , size_t index )
```

**Result:** pointer to variable description.

**Call shape [`rt_output_variable`](../ml.lm2#L2229):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_variable(input_context input_index)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-225) · [nnabla_c_runtime/src/runtime/runtime.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-365)

Source: [runtime.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-283) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210) · [runtime.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-290) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:290 (nnabla_c_runtime: rt_output_variable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-290) · [LMX adapter: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2210)


<a id="method-capi_8553347ed4ad0f7f"></a>
## `rt_set_free`

user set free func.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_free_user_free_callback` | [in] |

```c
void rt_set_free ( void ( * user_free ) ( void * ptr ) )
```

**Native result:** `void`.

**Call shape [`rt_set_free`](../ml.lm2#L2028):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_free(input_user_free)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-42) · [nnabla_c_runtime/src/runtime/runtime.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-66)

Source: [runtime.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-309) · [LMX adapter: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2023) · [runtime.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-311) · [LMX adapter: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2023)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:311 (nnabla_c_runtime: rt_set_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-311) · [LMX adapter: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2023)


<a id="method-capi_c43222506a7d1d2f"></a>
## `rt_set_malloc`

user set malloc func.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_malloc_user_malloc_callback` | [in] |

```c
void rt_set_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

**Native result:** `void`.

**Call shape [`rt_set_malloc`](../ml.lm2#L2048):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_malloc(input_user_malloc)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-41) · [nnabla_c_runtime/src/runtime/runtime.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-58)

Source: [runtime.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-305) · [LMX adapter: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2043) · [runtime.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-307) · [LMX adapter: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2043)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:307 (nnabla_c_runtime: rt_set_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-307) · [LMX adapter: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2043)


<a id="method-capi_d6bb4ddce729a7a3"></a>
## `rt_set_variable_free`

user set variable free func.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_variable_free_user_free_callback` | [in] |

```c
void rt_set_variable_free ( void ( * user_free ) ( void * ptr ) )
```

**Native result:** `void`.

**Call shape [`rt_set_variable_free`](../ml.lm2#L2068):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_free(input_user_free)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-40) · [nnabla_c_runtime/src/runtime/runtime.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-50)

Source: [runtime.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-301) · [LMX adapter: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2063) · [runtime.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-303) · [LMX adapter: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2063)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:303 (nnabla_c_runtime: rt_set_variable_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-303) · [LMX adapter: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2063)


<a id="method-capi_dd8fe2de86e79c30"></a>
## `rt_set_variable_malloc`

user set variable malloc func.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_variable_malloc_user_malloc_callback` | [in] |

```c
void rt_set_variable_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

**Native result:** `void`.

**Call shape [`rt_set_variable_malloc`](../ml.lm2#L2088):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_malloc(input_user_malloc)
```

**C implementation — source variants:** [compat/src/runtime/runtime.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-39) · [nnabla_c_runtime/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-42)

Source: [runtime.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-297) · [LMX adapter: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2083) · [runtime.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-299) · [LMX adapter: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2083)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: runtime.h:299 (nnabla_c_runtime: rt_set_variable_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=en#line-299) · [LMX adapter: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-2083)
