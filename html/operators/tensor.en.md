# Tensors

Tensors — the mint and utensil libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `tensor`.

A tensor combines stored values with a shape. Check axis sizes before selecting element-wise arithmetic, matrix multiplication or an axis reduction. Model operations also use layer parameters and intermediate state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mint | [Help](../../docs/core_catalog/bindings/tensors_mint.help.lm2) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L5) | A compact tensor and inference implementation whose shape metadata describes the number of scalar elements. |
| utensil | [Help](../../docs/core_catalog/bindings/tensors_utensil.help.lm2) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L1001) | Tensor operations and neural-network utilities include a CPU mean-squared-error reduction with an optional gradient destination. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2210)

  **Call shape [`ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2210):**

  ```lm2
  tensor\utensil\ut_metal_ctx()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header — source variants:** [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [utensil.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-904)

  Source: [utensil.h:887](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_91e37f5c9f132766).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_metal_ctx](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)

- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2185)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2185):**

  ```lm2
  tensor\utensil\ut_to_device(input_t input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965)

  Source: [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_67a6f7bf3b9345ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_to_device](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)

- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2666)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2666):**

  ```lm2
  tensor\utensil\ut_sync_gpu(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959)

  Source: [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f86d061c889c1f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sync_gpu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)

- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2657)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2657):**

  ```lm2
  tensor\utensil\ut_sync_cpu(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944)

  Source: [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_16a0c5871a4194d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sync_cpu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)

- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2636)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2636):**

  ```lm2
  tensor\utensil\ut_retain(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052)

  Source: [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e856da260d74f016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_retain](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)

- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1100)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1100):**

  ```lm2
  tensor\utensil\ut_alloc(input_ndim input_dim input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993)

  Source: [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59c8723362d40f5e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)

- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2627)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2627):**

  ```lm2
  tensor\utensil\ut_clone(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027)

  Source: [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8dbff3b9f9b59fd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_clone](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)

- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2648)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2648):**

  ```lm2
  tensor\utensil\ut_free(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035)

  Source: [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14e57780f153cdb9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)

- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1082)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1082):**

  ```lm2
  tensor\utensil\ut_from_data(input_ndim input_dim input_data input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020)

  Source: [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c43ada477b4cb96).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_from_data](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)

- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1199)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1199):**

  ```lm2
  tensor\utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330)

  Source: [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c3b73b76ae911add).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)

- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2366)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2366):**

  ```lm2
  tensor\utensil\ut_linear_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385)

  Source: [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385) · [utensil.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_11f1a742d3eaf85c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385)

- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1062)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1062):**

  ```lm2
  tensor\utensil\ut_shape_new(input_ndim input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932)

  Source: [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_dcdb4f3d7d3283e1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_shape_new](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)

<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

| Arguments | Meaning and use |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Input tensor or array of `num_inputs` tensors to concatenate. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Axis count and new dimensions; reshape preserves element count. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Selected axes, axis count, slice bounds and strides. |
| `target_height`, `target_width`, `splits`, `n_split` | Resized image dimensions or split lengths and split count. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2201)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2201):**

  ```lm2
  tensor\utensil\ut_index(input_s input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938)

  Source: [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14388960473b2af6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_index](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)

- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1960)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1960):**

  ```lm2
  tensor\utensil\ut_view(input_t input_ndim input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054)

  Source: [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_28e70ff3070ea79c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_view](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)

- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L579)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Concatenate several tensors at a certain axis

  **Call shape [`mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L579):**

  ```lm2
  tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1322)

  Source: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_cb788388ea32c9f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_concat](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230)

- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L296)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Resize image to a certain target using bilinear interpolation

  **Call shape [`mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L296):**

  ```lm2
  tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1723)

  Source: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_790bfbde82b171bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_image_resize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243)

- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L444)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Main permute function that selects the appropriate implementation

  **Call shape [`mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L444):**

  ```lm2
  tensor\mint\mt_tensor_permute_dims(input_t input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2660)

  Source: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_eb0c11df479e7466).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_permute_dims](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312)

- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L463)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Reshape tensor in-place. The old and new shape should be compatible.

  **Call shape [`mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L463):**

  ```lm2
  tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3070)

  Source: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_73d23ad378630020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_reshape_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316)

- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L509)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Tensor slice

  **Call shape [`mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L509):**

  ```lm2
  tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2883)

  Source: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ad9ec8914531a3dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_slice](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319)

- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L407)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Split tensor into `n_split` parts

  **Call shape [`mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L407):**

  ```lm2
  tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3095)

  Source: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_33e9a4129d882ff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_split](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322)

- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L874)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Squeeze tensor at given axis

  **Call shape [`mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L874):**

  ```lm2
  tensor\mint\mt_tensor_squeeze_inplace(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3160)

  Source: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62863910810296d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_squeeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327)

- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L194)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Unsqueeze at given axis

  **Call shape [`mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L194):**

  ```lm2
  tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3152)

  Source: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2c4717a9147186af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_unsqueeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325)

- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1976)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1976):**

  ```lm2
  tensor\utensil\ut_reshape(input_t input_ndim input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067)

  Source: [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_37b2071d37fb5f49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_reshape](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)

- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2011)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2011):**

  ```lm2
  tensor\utensil\ut_transpose(input_t input_dim0 input_dim1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073)

  Source: [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9f400dfdb6cb70cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_transpose](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1892)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1892):**

  ```lm2
  tensor\utensil\ew_unary(input_a input_kern input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167)

  Source: [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2b46ff4a774d494d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_unary](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)

- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2150)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2150):**

  ```lm2
  tensor\utensil\ew_binary(input_a input_b input_kern input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182)

  Source: [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_085c65e734954d94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_binary](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)

- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1926)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1926):**

  ```lm2
  tensor\utensil\ut_scale(input_a input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213)

  Source: [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_baa56d9d476e3853).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_scale](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)

- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1293)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1293):**

  ```lm2
  tensor\utensil\ew_add(input_out input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155)

  Source: [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e871f22b6286960e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_add](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)

- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1305)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1305):**

  ```lm2
  tensor\utensil\ew_div(input_out input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164)

  Source: [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4fd522c4c1c363b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_div](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)

- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1346)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1346):**

  ```lm2
  tensor\utensil\ew_exp(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134)

  Source: [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6dd67b0735212499).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_exp](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)

- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1317)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1317):**

  ```lm2
  tensor\utensil\ew_mul(input_out input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161)

  Source: [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_02ce32afc8026286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_mul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)

- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1379)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1379):**

  ```lm2
  tensor\utensil\ew_neg(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131)

  Source: [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_267b0ee571ca14e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_neg](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)

- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1329)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1329):**

  ```lm2
  tensor\utensil\ew_sub(input_out input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158)

  Source: [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6f1f2850407cd481).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_sub](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)

- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L727)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise addition

  **Call shape [`mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L727):**

  ```lm2
  tensor\mint\mt_add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1233)

  Source: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_fc09cdc183d52517).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_add](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221)

- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L739)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise division

  **Call shape [`mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L739):**

  ```lm2
  tensor\mint\mt_div(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1689)

  Source: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_68f8dd7124abbc89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_div](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236)

- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L710)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise exponentiation

  **Call shape [`mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L710):**

  ```lm2
  tensor\mint\mt_exp(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1694)

  Source: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_4587ad6c4485d03e).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_exp](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238)

- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L426)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Standardize tensor RGB image. Both mu and std must have 3 elements.

  **Call shape [`mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L426):**

  ```lm2
  tensor\mint\mt_image_standardize(input_t input_mu input_std)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1798)

  Source: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1a1fc643fdb3f324).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_image_standardize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246)

- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L218)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Local response norm, as introduced in AlexNet paper

  **Call shape [`mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L218):**

  ```lm2
  tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1875)

  Source: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_b29a051fc5257f8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_local_response_norm](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253)

- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L763)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise multiplication

  **Call shape [`mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L763):**

  ```lm2
  tensor\mint\mt_mul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2453)

  Source: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_450a7a5d21c3a3c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_mul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267)

- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L775)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise subtraction

  **Call shape [`mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L775):**

  ```lm2
  tensor\mint\mt_sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2804)

  Source: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1fa233b5800a3352).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sub](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278)

- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L790)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Clone a tensor. The new tensor will manage its own memory region for its data.

  **Call shape [`mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L790):**

  ```lm2
  tensor\mint\mt_tensor_clone(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-744)

  Source: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62bcc0a0d156c544).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_clone](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299)

- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L805)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Get the number of elements of a tensor

  **Call shape [`mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L805):**

  ```lm2
  tensor\mint\mt_tensor_count_element(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-748)

  Source: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8ec8ab463f0558b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_count_element](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301)

- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L841)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Helper function to print tensor summary

  **Call shape [`mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L841):**

  ```lm2
  tensor\mint\mt_tensor_debug_info(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3226)

  Source: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d3f80f258667dbd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303)

- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L483)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  This function pads a tensor with up to 4 dimensions.

  **Call shape [`mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L483):**

  ```lm2
  tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2271)

  Source: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_545a72391594ef55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_pad](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310)

- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L863)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Print tensor content representation

  **Call shape [`mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L863):**

  ```lm2
  tensor\mint\mt_tensor_print(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3035)

  Source: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_927be6f2cd9bff60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_print](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314)

- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L160)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

  **Call shape [`mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L160):**

  ```lm2
  tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2813)

  Source: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3836ad0fea24b776).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_upsample](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283)

- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2532)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2532):**

  ```lm2
  tensor\utensil\ut_add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209)

  Source: [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_52be36968b5e4ae4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_add](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)

- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2542)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2542):**

  ```lm2
  tensor\utensil\ut_div(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212)

  Source: [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_45efe6caa18951e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_div](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)

- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2454)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2454):**

  ```lm2
  tensor\utensil\ut_exp(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202)

  Source: [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f00218bf6cf6b71e).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_exp](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)

- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2562)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2562):**

  ```lm2
  tensor\utensil\ut_mul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211)

  Source: [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c7ddaab11bb2a9e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_mul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)

- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2481)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2481):**

  ```lm2
  tensor\utensil\ut_neg(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201)

  Source: [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_09ef332fb7fb77ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_neg](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)

- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2572)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2572):**

  ```lm2
  tensor\utensil\ut_sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210)

  Source: [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc64f09763cab961).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sub](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Call template: `tensor\mt_tensor_count_element`

Count the elements of a CPU tensor with shape [2,3,4].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @tensor\mint\mt_tensor: t
        return: int
        run:
            return: tensor\mt_tensor_count_element(t)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `t` | A live CPU mt_tensor with ndim=3, shape=[2,3,4] and valid fixture-owned tensor storage. |

Conditions of this example:

- Build the actual CPU implementation once with MT_IMPLEMENTATION; a declaration-only include is insufficient.
- Use nonnegative dimensions whose product fits int; this fixture does not invoke GPU stubs.
- The fixture owns the tensor and frees it using mint's matching allocator API after the count.

The check expects the native result: `24`.

[LMX example](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L64)

Test execution status: `NOT_RUN`.

<a id="family-nn-matrix"></a>
### Matrix products

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Two matrices; the first matrix’s column count after transposition equals the second matrix’s row count. |
| `ta`, `tb` | Whether to transpose each operand before multiplication. |
| `m`, `n`, `k`, `c` | In `gemm`, output `c` is m×n and the product’s inner dimension is k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1046)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1046):**

  ```lm2
  tensor\utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235)

  Source: [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0b91f3608b77d01b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: gemm](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)

- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L751)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Matrix multiplication. Both a and b must have 2 dimensions.

  **Call shape [`mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L751):**

  ```lm2
  tensor\mint\mt_matmul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2171)

  Source: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0a4443a4477ca02f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_matmul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256)

- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2552)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2552):**

  ```lm2
  tensor\utensil\ut_matmul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250)

  Source: [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e277d14a04d4b4e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_matmul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)

- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2170)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2170):**

  ```lm2
  tensor\utensil\ut_matmul_t(input_a input_b input_ta input_tb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301)

  Source: [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_adbce6f8dc6ef61d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_matmul_t](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)

<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `model`, `name` | Model and the desired input/output name. |
| `x`, `t`, `w`, `b` | Input tensor, weights and bias; affine computes a matrix product and adds bias across output coordinates. |
| `l`, `cache`, `training` | Layer, retained intermediates and training mode. |
| `callbak`, `data`, `kind` | Custom-layer callback, its data and operation kind. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L909)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

  **Call shape [`mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L909):**

  ```lm2
  tensor\mint\mt_affine(input_x input_w input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1249)

  Source: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f23a2c432d8b3834).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_affine](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225)

- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L685)

  **Call shape [`mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L685):**

  ```lm2
  tensor\mint\mt_layer_debug_info(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4187)

  Source: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ec3cfd4dd518c4ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_layer_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L609)

  **Call shape [`mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L609):**

  ```lm2
  tensor\mint\mt_layer_kind_to_string(input_kind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3621)

  Source: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6d1b16293d2ef2f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_layer_kind_to_string](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95)

  **Call shape [`mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95):**

  ```lm2
  tensor\mint\mt_model_get_output(input_model input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4105)

  Source: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8f68a748d7ba8213).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_get_output](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L121)

  **Call shape [`mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L121):**

  ```lm2
  tensor\mint\mt_model_run(input_model input_callbak input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4120)

  Source: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_40288704a13c54d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_run](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108)

  **Call shape [`mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108):**

  ```lm2
  tensor\mint\mt_model_set_input(input_model input_name input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4172)

  Source: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_12add7468f0c2c38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_set_input](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1528)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  stats and updates running_mean/running_var (EMA); training=false normalises with the running stats instead (eval/inference), matching nn.BatchNorm2d.

  **Call shape [`ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1528):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392)

  Source: [utensil.h:2389](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2389) · [utensil.h:2392](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b32303707fde3df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392)

<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `input`, `t`, `axis` | Tensor and reduction axis. |
| `keep_dims` | Keeps the reduced axis with size 1. |
| `reduce_op`, `init_val` | Callback combining two values and initial accumulator value. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L238)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find maximum values along dimensions

  **Call shape [`mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L238):**

  ```lm2
  tensor\mint\mt_max(input_input input_axis input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2429)

  Source: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e14346718031e20b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_max](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261)

- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L251)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find mean values along dimensions

  **Call shape [`mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L251):**

  ```lm2
  tensor\mint\mt_mean(input_input input_axis input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2433)

  Source: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_51a4568d2922a976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_mean](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263)

- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L264)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find minimum values along dimensions

  **Call shape [`mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L264):**

  ```lm2
  tensor\mint\mt_min(input_input input_axis input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2448)

  Source: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_955e8c53bd63686b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_min](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265)

- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L384)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Generic reduce function

  **Call shape [`mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L384):**

  ```lm2
  tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2675)

  Source: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f06cb40a7ade7d6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_reduce](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269)

- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L277)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find sum values along dimensions

  **Call shape [`mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L277):**

  ```lm2
  tensor\mint\mt_sum(input_input input_axis input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2809)

  Source: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_abcf1e70168650a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sum](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280)

<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `shape`, `ndim` | Dimension array and axis count of a new tensor. |
| `value`, `values` | Common fill value or array of initial elements. |
| `t`, `model`, `l`, `c` | Tensor, model, layer or cache whose resources are released. |
| `dev` | Tensor-data storage device. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L694)

  **Call shape [`mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L694):**

  ```lm2
  tensor\mint\mt_model_free(input_model)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3590)

  Source: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_84fa6a45c30c06f6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor without value initialization

  **Call shape [`mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31):**

  ```lm2
  tensor\mint\mt_tensor_alloc(input_shape input_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3185)

  Source: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_7b860fe894029519).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290)

- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with a consant value

  **Call shape [`mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63):**

  ```lm2
  tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3199)

  Source: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3187fe68c01b575c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_fill](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292)

- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with random values, ranging from 0 to 1

  **Call shape [`mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43):**

  ```lm2
  tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3217)

  Source: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5b685e55776bfcfb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_random](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296)

- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with a specified array of values

  **Call shape [`mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83):**

  ```lm2
  tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3208)

  Source: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3f49313fce314214).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_values](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294)

- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L852)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Free tensor

  **Call shape [`mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L852):**

  ```lm2
  tensor\mint\mt_tensor_free(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3272)

  Source: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_71ba831c07f927f5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305)

- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1259)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1259):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_alloc(input_c input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373)

  Source: [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9455cd4b18870b14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)

- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2249)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2249):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573)

  Source: [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573) · [utensil.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e0f2c10238c9127).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573)

- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2236)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2236):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577)

  Source: [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577) · [utensil.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92d0513e387a6138).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577)

<a id="family-data"></a>
### Data and serialization

**Arguments:** `filename` — Serialized-model filename for reading/writing by the selected operation.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13)

  **Call shape [`mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13):**

  ```lm2
  tensor\mint\mt_model_load(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3570)

  Source: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_a93e2069b73af6a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_load](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L676)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

  **Call shape [`mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L676):**

  ```lm2
  tensor\mint\mt_tensor_load_image(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3281)

  Source: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2e17e0f214a978b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_load_image](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308)

<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `l`, `d`, `dev` | LayerNorm state, last-axis size and parameter storage device. |
| `x`, `cache`, `c` | Input tensor and statistics cache for subsequent backward; `cache_free` releases it. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1274)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1274):**

  ```lm2
  tensor\utensil\ut_layernorm_alloc(input_d input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430)

  Source: [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8149f5151d020171).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)

- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2353)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2353):**

  ```lm2
  tensor\utensil\ut_layernorm_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585)

  Source: [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585) · [utensil.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_458ae397d6beaa55).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585)

- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1690)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1690):**

  ```lm2
  tensor\utensil\ut_layernorm_forward(input_l input_x input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446)

  Source: [utensil.h:1445](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1445) · [utensil.h:1446](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2fb3e217e8d528e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446)

- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2340)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2340):**

  ```lm2
  tensor\utensil\ut_layernorm_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589)

  Source: [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589) · [utensil.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_57c2ad3a41a5a528).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589)

<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `t`, `input` | Input tensor; `_inplace` forms modify its data. |
| `out`, `n` | Output array and element count in low-level forms. |
| `alpha` | Negative-part slope for LeakyReLU. |
| `axis`, `dim` | Softmax axis or last-dimension size in a vector form. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1357)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1357):**

  ```lm2
  tensor\utensil\ew_hardsigmoid(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149)

  Source: [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_865df414a4cd29bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_hardsigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)

- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1368)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1368):**

  ```lm2
  tensor\utensil\ew_hardswish(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152)

  Source: [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2d6ff3fb9a1a2678).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_hardswish](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)

- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1390)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1390):**

  ```lm2
  tensor\utensil\ew_relu(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143)

  Source: [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc68fae88512fecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_relu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)

- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1401)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1401):**

  ```lm2
  tensor\utensil\ew_relu6(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146)

  Source: [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0ad7f5b083f9a609).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_relu6](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)

- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1412)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1412):**

  ```lm2
  tensor\utensil\ew_sigmoid(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137)

  Source: [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0c60b894c8c18922).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_sigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)

- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1423)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1423):**

  ```lm2
  tensor\utensil\ew_tanh(input_out input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140)

  Source: [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c105a1a0a4fdc4f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_tanh](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)

- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L138)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Leaky relu

  **Call shape [`mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L138):**

  ```lm2
  tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1869)

  Source: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_9c8d1033dfe4b583).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_leaky_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251)

- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L819)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Relu activation function, in-place version.

  **Call shape [`mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L819):**

  ```lm2
  tensor\mint\mt_relu_inplace(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2719)

  Source: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2fee9d9ad6b51807).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272)

- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L830)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Sigmoid activation function, in-place version.

  **Call shape [`mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L830):**

  ```lm2
  tensor\mint\mt_sigmoid_inplace(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2771)

  Source: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0adfb184da699e0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sigmoid_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274)

- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L178)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  softmax

  **Call shape [`mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L178):**

  ```lm2
  tensor\mint\mt_softmax(input_input input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2780)

  Source: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_629e7060c7e095e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_softmax](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276)

- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2463)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2463):**

  ```lm2
  tensor\utensil\ut_hardsigmoid(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207)

  Source: [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba790c753ff5b3f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_hardsigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)

- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2472)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2472):**

  ```lm2
  tensor\utensil\ut_hardswish(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208)

  Source: [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e65bfe2bdcff6716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_hardswish](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)

- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2490)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2490):**

  ```lm2
  tensor\utensil\ut_relu(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205)

  Source: [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0311d7424c879691).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)

- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2499)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2499):**

  ```lm2
  tensor\utensil\ut_relu6(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206)

  Source: [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b06f42dcac6781d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu6](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)

- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2508)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2508):**

  ```lm2
  tensor\utensil\ut_sigmoid(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203)

  Source: [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ca8baa0b3489ccb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)

- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1942)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1942):**

  ```lm2
  tensor\utensil\ut_softmax(input_t input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739)

  Source: [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6b31a9e74566d319).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_softmax](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)

- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2517)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2517):**

  ```lm2
  tensor\utensil\ut_tanh(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204)

  Source: [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_702e99d31a2cff30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_tanh](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L316)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

  **Call shape [`mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L316):**

  ```lm2
  tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-765)

  Source: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e7e7b4bb34eabf47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_adaptive_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219)

- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L338)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Average pooling

  **Call shape [`mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L338):**

  ```lm2
  tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1269)

  Source: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8766bad795ecbff4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227)

- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L559)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Convolution 2d

  **Call shape [`mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L559):**

  ```lm2
  tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1520)

  Source: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6a205b43351af0cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_convolve_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232)

- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L889)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

  **Call shape [`mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L889):**

  ```lm2
  tensor\mint\mt_global_avg_pool_2d(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1696)

  Source: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_c17d632f5a0cfc8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_global_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241)

- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L360)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

  **Call shape [`mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L360):**

  ```lm2
  tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2204)

  Source: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d437989e58b19361).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_maxpool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258)

- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2034)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  (padding counts as zero, matching PyTorch's count_include_pad=True default)

  **Call shape [`ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2034):**

  ```lm2
  tensor\utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691)

  Source: [utensil.h:2689](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2689) · [utensil.h:2691](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_34f7cef6fb928adb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_avgpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)

- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2077)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2077):**

  ```lm2
  tensor\utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636)

  Source: [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ee8ebacd9ad53d8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_col2im](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)

- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1179)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1179):**

  ```lm2
  tensor\utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676)

  Source: [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_557e3be547b1ed3f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)

- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2275)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2275):**

  ```lm2
  tensor\utensil\ut_conv1d_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768)

  Source: [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768) · [utensil.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0d8abb8b15a44573).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768)

- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1568)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1568):**

  ```lm2
  tensor\utensil\ut_conv1d_forward(input_l input_x input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685)

  Source: [utensil.h:1684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1684) · [utensil.h:1685](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3eddd40cbd8da0e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685)

- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2262)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2262):**

  ```lm2
  tensor\utensil\ut_conv1d_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772)

  Source: [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772) · [utensil.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_47ec9aefa7976e52).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772)

- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1128)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1128):**

  ```lm2
  tensor\utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023)

  Source: [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fe64cd1b5f868859).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)

- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2301)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2301):**

  ```lm2
  tensor\utensil\ut_conv2d_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196)

  Source: [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196) · [utensil.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_420418002bd240ae).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196)

- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1608)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1608):**

  ```lm2
  tensor\utensil\ut_conv2d_forward(input_l input_x input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033)

  Source: [utensil.h:2032](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2032) · [utensil.h:2033](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b77568783e1ab562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033)

- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2288)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2288):**

  ```lm2
  tensor\utensil\ut_conv2d_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201)

  Source: [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201) · [utensil.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7ec4c9b337a87d2c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201)

- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1154)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1154):**

  ```lm2
  tensor\utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213)

  Source: [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_118ec78122f0629f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)

- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2327)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2327):**

  ```lm2
  tensor\utensil\ut_dwconv2d_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361)

  Source: [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361) · [utensil.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cfc95059a5a34f0b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361)

- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1650)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  filter (no cross-channel mixing) -- the depthwise half of a depthwise- separable conv; follow with a 1x1 ut_conv2d for the pointwise half.

  **Call shape [`ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1650):**

  ```lm2
  tensor\utensil\ut_dwconv2d_forward(input_l input_x input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224)

  Source: [utensil.h:2221](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2221) · [utensil.h:2224](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fcf75e38df77fecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224)

- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2314)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2314):**

  ```lm2
  tensor\utensil\ut_dwconv2d_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365)

  Source: [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365) · [utensil.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e9fd67eabb07f27e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365)

- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2681)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  ========================================================= Pooling =========================================================

  **Call shape [`ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2681):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588)

  Source: [utensil.h:2582](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2582) · [utensil.h:2588](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5c1951294be48454).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_global_avgpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)

- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2047)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2047):**

  ```lm2
  tensor\utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598)

  Source: [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_671ce4019116b561).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_im2col](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)

- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2130)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2130):**

  ```lm2
  tensor\utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643)

  Source: [utensil.h:2642](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2642) · [utensil.h:2643](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e8dccb2903cea976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643)

- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2418)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2418):**

  ```lm2
  tensor\utensil\ut_maxpool2d_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684)

  Source: [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684) · [utensil.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2da7a865648580f4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | LSTM state, input/hidden widths and device. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Single-step/sequence input and initial/previous hidden and cell states. |
| `h_n`, `c_n`, `c_out` | Final sequence states or the step’s new cell state. |
| `cache`, `c` | Retained backward intermediates; the respective `cache_free` operations release them. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1221)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  ========================================================= LSTM ========================================================= Vanilla single-layer LSTM. The two big matmuls per step (x@W_ih, h@W_hh) go through ut_matmul, so they run on whichever device the weights/inputs are on; the gating nonlinearities and state update are a plain CPU loop, the same way conv1d/conv2d finish their bias-add and layernorm/batchnorm2d compute their statistics. Stacking layers or running bidirectionally is left to the caller — wire two ut_lstm instances together.

  **Call shape [`ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1221):**

  ```lm2
  tensor\utensil\ut_lstm_alloc(input_in input_hidden input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787)

  Source: [utensil.h:1777](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1777) · [utensil.h:1787](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59216c3c357f44e1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)

- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2392)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2392):**

  ```lm2
  tensor\utensil\ut_lstm_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931)

  Source: [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931) · [utensil.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7bc12295fea6f554).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931)

- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1843)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  cache may be NULL for an inference-only pass (no per-step gate state is kept, same as passing NULL to any other layer's _forward in this file). Returns h_seq [T,B,hidden]; writes the final state into *h_n/*c_n if given (both freshly owned tensors the caller must free).

  **Call shape [`ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1843):**

  ```lm2
  tensor\utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946)

  Source: [utensil.h:1941](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1941) · [utensil.h:1946](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a4d096f293fd92fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_forward_seq](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946)

- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2379)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2379):**

  ```lm2
  tensor\utensil\ut_lstm_free(input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936)

  Source: [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92ec5eff87bb8ad3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936)

- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2405)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2405):**

  ```lm2
  tensor\utensil\ut_lstm_seq_cache_free(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013)

  Source: [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013) · [utensil.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9825136145cf75b9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_seq_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013)

- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1814)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  state into *c_out:[B,hidden] (required; caller owns the returned tensor and typically feeds it back in as c_prev on the next step).

  **Call shape [`ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1814):**

  ```lm2
  tensor\utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804)

  Source: [utensil.h:1801](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1801) · [utensil.h:1804](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8122b140bc2822c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `l` | Linear layer containing a weight matrix and bias. |
| `x` | Input tensor whose last dimension matches the layer’s input width; the result has the layer’s output width. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1707)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  out = x @ W + bias

  **Call shape [`ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1707):**

  ```lm2
  tensor\utensil\ut_linear_forward(input_l input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339)

  Source: [utensil.h:1337](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1337) · [utensil.h:1339](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8f9847aea7bbb0c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2614)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2614):**

  ```lm2
  tensor\utensil\ut_mse(input_pred input_target input_grad_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808)

  Source: [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_39f1c95ba963d9cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_mse](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)

- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L531)

  **Native build profile:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Perform instance normalization

  **Call shape [`mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L531):**

  ```lm2
  tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mint.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1812)

  Source: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5ddf7975f330e3f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_instance_normalize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248)

- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1469)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1469):**

  ```lm2
  tensor\utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879)

  Source: [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e73600adbdf136ec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)

- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2223)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2223):**

  ```lm2
  tensor\utensil\ut_adam_free(input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924)

  Source: [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_aa9ef598a469c5a3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)

- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1484)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1484):**

  ```lm2
  tensor\utensil\ut_adam_step(input_o input_clip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898)

  Source: [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e39a0f2c0dd62a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)

- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2106)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2106):**

  ```lm2
  tensor\utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713)

  Source: [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4da17210055bc61b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_avgpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)

- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1506)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1506):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497)

  Source: [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497) · [utensil.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_95f7ded0bddf847a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497)

- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1550)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1550):**

  ```lm2
  tensor\utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723)

  Source: [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723) · [utensil.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8b44ac173c4d995f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723)

- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1590)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1590):**

  ```lm2
  tensor\utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110)

  Source: [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110) · [utensil.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_502e0fcc8455fd43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110)

- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1910)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1910):**

  ```lm2
  tensor\utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784)

  Source: [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_856e80e7a2f7330e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_cross_entropy](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)

- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1630)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1630):**

  ```lm2
  tensor\utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283)

  Source: [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283) · [utensil.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4d4dbabf530717a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283)

- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1994)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1994):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615)

  Source: [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c242de238dfd36b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_global_avgpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)

- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1672)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1672):**

  ```lm2
  tensor\utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526)

  Source: [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526) · [utensil.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2c490674af9c2e3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526)

- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1729)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1729):**

  ```lm2
  tensor\utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362)

  Source: [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362) · [utensil.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6eb76c8d41b7d9f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362)

- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1762)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  zeroed [B,hidden] tensor at the last step of a sequence). Accumulates into dW_ih/dW_hh/db (caller-owned accumulators, like every other _backward in this file); writes fresh *dx/*dh_prev/*dc_prev.

  **Call shape [`ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1762):**

  ```lm2
  tensor\utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864)

  Source: [utensil.h:1859](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1859) · [utensil.h:1864](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_86807652916e09e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864)

- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1788)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  timestep (zero everywhere except where h_t is actually consumed — e.g. only the last slice populated for a many-to-one classifier that reads h_n). Accumulates into dW_ih/dW_hh/db; returns dx_seq [T,B,in].

  **Call shape [`ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1788):**

  ```lm2
  tensor\utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985)

  Source: [utensil.h:1981](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1981) · [utensil.h:1985](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a6c1bf189d0b1acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_backward_seq](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985)

- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1859)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1859):**

  ```lm2
  tensor\utensil\ut_maxpool2d_backward(input_cache input_grad_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675)

  Source: [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675) · [utensil.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba29f2833046dda4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675)

- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2587)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2587):**

  ```lm2
  tensor\utensil\ut_relu6_backward(input_grad_out input_fwd_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409)

  Source: [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7415e2194fd7b8de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu6_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)

- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2597)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2597):**

  ```lm2
  tensor\utensil\ut_relu_backward(input_grad_out input_fwd_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390)

  Source: [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_971eb252d9239dbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)

- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1443)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1443):**

  ```lm2
  tensor\utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826)

  Source: [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5512d57b6417827d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)

- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2431)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2431):**

  ```lm2
  tensor\utensil\ut_sgd_free(input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869)

  Source: [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3272f0466d3f1099).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)

- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1874)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1874):**

  ```lm2
  tensor\utensil\ut_sgd_step(input_o input_clip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849)

  Source: [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c74cadd544333d6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)

- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2440)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2440):**

  ```lm2
  tensor\utensil\ut_sgd_zero(input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844)

  Source: [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c623ee54b426341b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_zero](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)

<a id="example-capi_39f1c95ba963d9cb"></a>
### Call template: `tensor\ut_mse`

Compare prediction [1,3] with target [1,1]; the mean of squared differences is 2.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @tensor\utensil\ut_tensor: pred
        @tensor\utensil\ut_tensor: target
        @tensor\utensil\ut_tensor: grad_in
        return: float
        run:
            return: tensor\ut_mse(pred target grad_in)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pred` | A live two-element UT_CPU tensor with data [1.0,3.0]. |
| `target` | A distinct live UT_CPU tensor of the same shape with data [1.0,1.0]. |
| `grad_in` | An admitted null ut_tensor pointer, selecting loss calculation without a gradient output. |

Conditions of this example:

- Compile the implementation-bearing utensil header in one translation unit and select UT_CPU.
- Both inputs have the same nonzero element count. No Metal/GPU stub is used.
- The inputs are borrowed; the fixture releases both tensors with the library's reference-count/lifetime API after the call.

The check expects the native result: `2.0`.

[LMX example](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L59) · [LMX test](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L74)

Test execution status: `NOT_RUN`.

<a id="purpose-utilities"></a>
## Random-value generation

| Arguments | Meaning and use |
| --- | --- |
| `ndim`, `dim` | Axis count and dimensions of the tensor to create. |
| `mean`, `stddev` | Normal-distribution mean and standard deviation. |
| `dev` | Result storage device. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1243)

  **Native build profile:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1243):**

  ```lm2
  tensor\utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007)

  Source: [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b6beaacb0d6c64bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_randn](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)

[All operator groups](../operators.en.md)
