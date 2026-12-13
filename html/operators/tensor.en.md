# Tensors

Tensors — the mint and utensil libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `tensor`.

A tensor combines stored values with a shape. Check axis sizes before selecting element-wise arithmetic, matrix multiplication or an axis reduction. Model operations also use layer parameters and intermediate state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| mint | [Help](../../docs/core_catalog/bindings/tensors_mint.help.lm2) · [Example](../../docs/core_catalog/bindings/help/tensors_mint.md#example) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L5) | A compact tensor and inference implementation whose shape metadata describes the number of scalar elements. |
| utensil | [Help](../../docs/core_catalog/bindings/tensors_utensil.help.lm2) · [Example](../../docs/core_catalog/bindings/help/tensors_utensil.md#example) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L1005) | Tensor operations and neural-network utilities include a CPU mean-squared-error reduction with an optional gradient destination. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2237)

  **Call shape [`ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2237):**

  ```lm2
  tensor\utensil\ut_metal_ctx()
  ```

  **Implementation in header — source variants:** [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232) · [utensil.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-904) · [LMX adapter: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)

  Source: [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_91e37f5c9f132766).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:887 (utensil: ut_metal_ctx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)

- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2212)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2212):**

  ```lm2
  tensor\utensil\ut_to_device(input_t input_dev)
  ```

  **Implementation in header:** [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)

  Source: [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_67a6f7bf3b9345ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:965 (utensil: ut_to_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)

- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2704)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2704):**

  ```lm2
  tensor\utensil\ut_sync_gpu(input_t)
  ```

  **Implementation in header:** [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  Source: [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f86d061c889c1f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:959 (utensil: ut_sync_gpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2695)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2695):**

  ```lm2
  tensor\utensil\ut_sync_cpu(input_t)
  ```

  **Implementation in header:** [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  Source: [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_16a0c5871a4194d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:944 (utensil: ut_sync_cpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2674)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2674):**

  ```lm2
  tensor\utensil\ut_retain(input_t)
  ```

  **Implementation in header:** [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

  Source: [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e856da260d74f016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1052 (utensil: ut_retain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1104)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1104):**

  ```lm2
  tensor\utensil\ut_alloc(input_ndim input_dim input_dev)
  ```

  **Implementation in header:** [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)

  Source: [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59c8723362d40f5e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:993 (utensil: ut_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)

- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2665)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2665):**

  ```lm2
  tensor\utensil\ut_clone(input_t)
  ```

  <a id="worked-capi_8dbff3b9f9b59fd7"></a>
  **LMX example · `ut_clone`**

  Save the address returned by `ut_clone` and check it before accessing the data.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_clone(t)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

  Source: [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8dbff3b9f9b59fd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1027 (utensil: ut_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2686)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2686):**

  ```lm2
  tensor\utensil\ut_free(input_t)
  ```

  **Implementation in header:** [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  Source: [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14e57780f153cdb9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1035 (utensil: ut_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1086)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1086):**

  ```lm2
  tensor\utensil\ut_from_data(input_ndim input_dim input_data input_dev)
  ```

  **Implementation in header:** [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)

  Source: [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c43ada477b4cb96).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1020 (utensil: ut_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)

- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203):**

  ```lm2
  tensor\utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
  ```

  **Implementation in header:** [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)

  Source: [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c3b73b76ae911add).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1330 (utensil: ut_linear_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)

- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2400)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2400):**

  ```lm2
  tensor\utensil\ut_linear_free(input_l)
  ```

  **Implementation in header:** [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)

  Source: [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_11f1a742d3eaf85c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1385 (utensil: ut_linear_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)

- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1066)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1066):**

  ```lm2
  tensor\utensil\ut_shape_new(input_ndim input_dim)
  ```

  **Implementation in header:** [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)

  Source: [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_dcdb4f3d7d3283e1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:932 (utensil: ut_shape_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)

<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

| Arguments | Meaning and use |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Input tensor or array of `num_inputs` tensors to concatenate. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Axis count and new dimensions; reshape preserves element count. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Selected axes, axis count, slice bounds and strides. |
| `target_height`, `target_width`, `splits`, `n_split` | Resized image dimensions or split lengths and split count. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2228)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2228):**

  ```lm2
  tensor\utensil\ut_index(input_s input_idx)
  ```

  **Implementation in header:** [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)

  Source: [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14388960473b2af6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:938 (utensil: ut_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)

- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1985)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1985):**

  ```lm2
  tensor\utensil\ut_view(input_t input_ndim input_dim)
  ```

  **Implementation in header:** [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)

  Source: [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_28e70ff3070ea79c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1054 (utensil: ut_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)

- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L582)

  Concatenate several tensors at a certain axis

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L582):**

  ```lm2
  tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
  ```

  **Implementation in header:** [mint.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1322) · [LMX adapter: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)

  Source: [mint.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-229) · [LMX adapter: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567) · [mint.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-230) · [LMX adapter: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_cb788388ea32c9f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:230 (mint: mt_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-230) · [LMX adapter: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)

- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L298)

  Resize image to a certain target using bilinear interpolation

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L298):**

  ```lm2
  tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
  ```

  <a id="worked-capi_790bfbde82b171bc"></a>
  **LMX example · `mt_image_resize`**

  Save the address returned by `mt_image_resize` and check it before accessing the data.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_image_resize(t target_height target_width)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)

  Source: [mint.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-242) · [LMX adapter: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283) · [mint.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-243) · [LMX adapter: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_790bfbde82b171bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:243 (mint: mt_image_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-243) · [LMX adapter: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)

- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L447)

  Main permute function that selects the appropriate implementation

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L447):**

  ```lm2
  tensor\mint\mt_tensor_permute_dims(input_t input_dims)
  ```

  **Implementation in header:** [mint.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2660) · [LMX adapter: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)

  Source: [mint.h:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2659) · [LMX adapter: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434) · [mint.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-312) · [LMX adapter: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_eb0c11df479e7466).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:312 (mint: mt_tensor_permute_dims)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-312) · [LMX adapter: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)

- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L466)

  Reshape tensor in-place. The old and new shape should be compatible.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L466):**

  ```lm2
  tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
  ```

  **Implementation in header:** [mint.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3070) · [LMX adapter: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)

  Source: [mint.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-315) · [LMX adapter: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452) · [mint.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-316) · [LMX adapter: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_73d23ad378630020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:316 (mint: mt_tensor_reshape_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-316) · [LMX adapter: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)

- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L512)

  Tensor slice

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L512):**

  ```lm2
  tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
  ```

  **Implementation in header:** [mint.h:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2883) · [LMX adapter: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)

  Source: [mint.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-318) · [LMX adapter: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491) · [mint.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-319) · [LMX adapter: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ad9ec8914531a3dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:319 (mint: mt_tensor_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-319) · [LMX adapter: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)

- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L410)

  Split tensor into `n_split` parts

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L410):**

  ```lm2
  tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
  ```

  **Implementation in header:** [mint.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3095) · [LMX adapter: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)

  Source: [mint.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-321) · [LMX adapter: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392) · [mint.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-322) · [LMX adapter: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_33e9a4129d882ff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:322 (mint: mt_tensor_split)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-322) · [LMX adapter: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)

- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L878)

  Squeeze tensor at given axis

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L878):**

  ```lm2
  tensor\mint\mt_tensor_squeeze_inplace(input_t)
  ```

  **Implementation in header:** [mint.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3160) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-326) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-327) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62863910810296d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:327 (mint: mt_tensor_squeeze_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-327) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L196)

  Unsqueeze at given axis

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L196):**

  ```lm2
  tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
  ```

  **Implementation in header:** [mint.h:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3152) · [LMX adapter: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)

  Source: [mint.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-324) · [LMX adapter: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184) · [mint.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-325) · [LMX adapter: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2c4717a9147186af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:325 (mint: mt_tensor_unsqueeze_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-325) · [LMX adapter: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)

- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L2001)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L2001):**

  ```lm2
  tensor\utensil\ut_reshape(input_t input_ndim input_dims)
  ```

  **Implementation in header:** [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)

  Source: [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_37b2071d37fb5f49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1067 (utensil: ut_reshape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)

- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2036)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2036):**

  ```lm2
  tensor\utensil\ut_transpose(input_t input_dim0 input_dim1)
  ```

  **Implementation in header:** [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)

  Source: [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9f400dfdb6cb70cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1073 (utensil: ut_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1917)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1917):**

  ```lm2
  tensor\utensil\ew_unary(input_a input_kern input_fn)
  ```

  **Implementation in header:** [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)

  Source: [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2b46ff4a774d494d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1167 (utensil: ew_unary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)

- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2177)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2177):**

  ```lm2
  tensor\utensil\ew_binary(input_a input_b input_kern input_fn)
  ```

  **Implementation in header:** [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)

  Source: [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_085c65e734954d94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1182 (utensil: ew_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)

- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1951)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1951):**

  ```lm2
  tensor\utensil\ut_scale(input_a input_s)
  ```

  **Implementation in header:** [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)

  Source: [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_baa56d9d476e3853).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1213 (utensil: ut_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)

- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1297)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1297):**

  ```lm2
  tensor\utensil\ew_add(input_out input_a input_b input_n)
  ```

  **Implementation in header:** [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  Source: [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e871f22b6286960e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1155 (utensil: ew_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1309)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1309):**

  ```lm2
  tensor\utensil\ew_div(input_out input_a input_b input_n)
  ```

  **Implementation in header:** [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  Source: [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4fd522c4c1c363b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1164 (utensil: ew_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1350)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1350):**

  ```lm2
  tensor\utensil\ew_exp(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6dd67b0735212499).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1134 (utensil: ew_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1321)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1321):**

  ```lm2
  tensor\utensil\ew_mul(input_out input_a input_b input_n)
  ```

  **Implementation in header:** [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  Source: [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_02ce32afc8026286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1161 (utensil: ew_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1383)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1383):**

  ```lm2
  tensor\utensil\ew_neg(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_267b0ee571ca14e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1131 (utensil: ew_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1333)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1333):**

  ```lm2
  tensor\utensil\ew_sub(input_out input_a input_b input_n)
  ```

  **Implementation in header:** [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  Source: [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6f1f2850407cd481).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1158 (utensil: ew_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L731)

  Element-wise addition

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L731):**

  ```lm2
  tensor\mint\mt_add(input_a input_b)
  ```

  **Implementation in header:** [mint.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1233) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  Source: [mint.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-220) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-221) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_fc09cdc183d52517).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:221 (mint: mt_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-221) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L743)

  Element-wise division

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L743):**

  ```lm2
  tensor\mint\mt_div(input_a input_b)
  ```

  **Implementation in header:** [mint.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1689) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  Source: [mint.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-235) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-236) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_68f8dd7124abbc89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:236 (mint: mt_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-236) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L714)

  Element-wise exponentiation

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L714):**

  ```lm2
  tensor\mint\mt_exp(input_a)
  ```

  <a id="worked-capi_4587ad6c4485d03e"></a>
  **LMX example · `mt_exp`**

  Save the address returned by `mt_exp` and check it before accessing the data.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_exp(a)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1694) · [LMX adapter: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)

  Source: [mint.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-237) · [LMX adapter: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703) · [mint.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-238) · [LMX adapter: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_4587ad6c4485d03e).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:238 (mint: mt_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-238) · [LMX adapter: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)

- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L429)

  Standardize tensor RGB image. Both mu and std must have 3 elements.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L429):**

  ```lm2
  tensor\mint\mt_image_standardize(input_t input_mu input_std)
  ```

  **Implementation in header:** [mint.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1798) · [LMX adapter: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)

  Source: [mint.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-245) · [LMX adapter: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415) · [mint.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-246) · [LMX adapter: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1a1fc643fdb3f324).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:246 (mint: mt_image_standardize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-246) · [LMX adapter: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)

- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L220)

  Local response norm, as introduced in AlexNet paper

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L220):**

  ```lm2
  tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
  ```

  **Implementation in header:** [mint.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1875) · [LMX adapter: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)

  Source: [mint.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-252) · [LMX adapter: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201) · [mint.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-253) · [LMX adapter: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_b29a051fc5257f8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:253 (mint: mt_local_response_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-253) · [LMX adapter: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)

- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L767)

  Element-wise multiplication

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L767):**

  ```lm2
  tensor\mint\mt_mul(input_a input_b)
  ```

  **Implementation in header:** [mint.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2453) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  Source: [mint.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-266) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-267) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_450a7a5d21c3a3c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:267 (mint: mt_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-267) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L779)

  Element-wise subtraction

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L779):**

  ```lm2
  tensor\mint\mt_sub(input_a input_b)
  ```

  **Implementation in header:** [mint.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2804) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  Source: [mint.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-277) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-278) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1fa233b5800a3352).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:278 (mint: mt_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-278) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L794)

  Clone a tensor. The new tensor will manage its own memory region for its data.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L794):**

  ```lm2
  tensor\mint\mt_tensor_clone(input_t)
  ```

  **Implementation in header:** [mint.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-744) · [LMX adapter: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)

  Source: [mint.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-297) · [LMX adapter: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783) · [mint.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-299) · [LMX adapter: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62bcc0a0d156c544).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:299 (mint: mt_tensor_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-299) · [LMX adapter: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)

- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L809)

  Get the number of elements of a tensor

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L809):**

  ```lm2
  tensor\mint\mt_tensor_count_element(input_t)
  ```

  **Implementation in header:** [mint.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-748) · [LMX adapter: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)

  Source: [mint.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-300) · [LMX adapter: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798) · [mint.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-301) · [LMX adapter: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8ec8ab463f0558b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:301 (mint: mt_tensor_count_element)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-301) · [LMX adapter: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)

- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L845)

  Helper function to print tensor summary

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L845):**

  ```lm2
  tensor\mint\mt_tensor_debug_info(input_t)
  ```

  **Implementation in header:** [mint.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3226) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-302) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-303) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d3f80f258667dbd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:303 (mint: mt_tensor_debug_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-303) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L486)

  This function pads a tensor with up to 4 dimensions.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L486):**

  ```lm2
  tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  constant_val: Value for constant padding (unused in reflect mode)

  </details>

  **Implementation in header:** [mint.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2271) · [LMX adapter: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)

  Source: [mint.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2264) · [LMX adapter: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471) · [mint.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-310) · [LMX adapter: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_545a72391594ef55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:310 (mint: mt_tensor_pad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-310) · [LMX adapter: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)

- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L867)

  Print tensor content representation

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L867):**

  ```lm2
  tensor\mint\mt_tensor_print(input_t)
  ```

  **Implementation in header:** [mint.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3035) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-313) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-314) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_927be6f2cd9bff60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:314 (mint: mt_tensor_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-314) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L162)

  Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L162):**

  ```lm2
  tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
  ```

  **Implementation in header:** [mint.h:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2813) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)

  Source: [mint.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-281) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144) · [mint.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-283) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3836ad0fea24b776).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:283 (mint: mt_upsample)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-283) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)

- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2570)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2570):**

  ```lm2
  tensor\utensil\ut_add(input_a input_b)
  ```

  **Implementation in header:** [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  Source: [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_52be36968b5e4ae4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1209 (utensil: ut_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2580)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2580):**

  ```lm2
  tensor\utensil\ut_div(input_a input_b)
  ```

  **Implementation in header:** [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  Source: [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_45efe6caa18951e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1212 (utensil: ut_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2492)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2492):**

  ```lm2
  tensor\utensil\ut_exp(input_a)
  ```

  **Implementation in header:** [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f00218bf6cf6b71e).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1202 (utensil: ut_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2600)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2600):**

  ```lm2
  tensor\utensil\ut_mul(input_a input_b)
  ```

  **Implementation in header:** [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  Source: [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c7ddaab11bb2a9e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1211 (utensil: ut_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2519)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2519):**

  ```lm2
  tensor\utensil\ut_neg(input_a)
  ```

  **Implementation in header:** [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_09ef332fb7fb77ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1201 (utensil: ut_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2610)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2610):**

  ```lm2
  tensor\utensil\ut_sub(input_a input_b)
  ```

  **Implementation in header:** [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  Source: [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc64f09763cab961).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1210 (utensil: ut_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### LMX example · `mt_tensor_count_element`

A CPU tensor has dimensions 2 × 3 × 4. Count its elements for a linear traversal.

```lm2
TensorElements:
    @tensor\mint\mt_tensor: samples
    return: int
    run:
        return: tensor\mint\mt_tensor_count_element(samples)
```

There are 24 elements, with linear indices 0 through 23.

[`mt_tensor_count_element`](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8ec8ab463f0558b0) · [Reference inputs](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L64)

**Practical examples**

- [A Mint matrix product](../../docs/core_catalog/bindings/help/tensors_mint.md#scenario-more_science_mint_matrix_product)

<a id="family-nn-matrix"></a>
### Matrix products

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Two matrices; the first matrix’s column count after transposition equals the second matrix’s row count. |
| `ta`, `tb` | Whether to transpose each operand before multiplication. |
| `m`, `n`, `k`, `c` | In `gemm`, output `c` is m×n and the product’s inner dimension is k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1050)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1050):**

  ```lm2
  tensor\utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
  ```

  **Implementation in header:** [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)

  Source: [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0b91f3608b77d01b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1235 (utensil: gemm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)

- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L755)

  Matrix multiplication. Both a and b must have 2 dimensions.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L755):**

  ```lm2
  tensor\mint\mt_matmul(input_a input_b)
  ```

  <a id="worked-capi_0a4443a4477ca02f"></a>
  **LMX example · `mt_matmul`**

  Save the address returned by `mt_matmul` and check it before accessing the data.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_matmul(a b)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2171) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  Source: [mint.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-255) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-256) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0a4443a4477ca02f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:256 (mint: mt_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-256) · [LMX adapter: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

  <a id="scenario-more_science_mint_matrix_product"></a>
  **A Mint matrix product**

  Multiply the 2×2 matrices [[1,2],[3,4]] and [[2,0],[1,2]], with elements stored by rows.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/tensor.lm2"

  MintMatrixProduct:
      return: int
      run:
          [2]int: shape := [2, 2]
          [4]float: av := [1, 2, 3, 4]
          [4]float: bv := [2, 0, 1, 2]
          [4]float: expected := [4, 4, 10, 8]
          @tensor\mint\mt_tensor: a := tensor\mt_tensor_alloc_values(@shape[0] 2 @av[0])
          @tensor\mint\mt_tensor: b := tensor\mt_tensor_alloc_values(@shape[0] 2 @bv[0])
          Standard\assert(a != 0 && b != 0)
          @tensor\mint\mt_tensor: out := tensor\mt_matmul(a b)
          Standard\assert(out != 0)
          Standard\assert(out\ndim = 2 && out\shape[0] = 2 && out\shape[1] = 2)
          int: i := 0
          while: i < 4
              Standard\assert(out\data[i] = expected[i])
              i := i + 1
          tensor\mt_tensor_free(out)
          tensor\mt_tensor_free(b)
          tensor\mt_tensor_free(a)
          Standard\puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  The product is [[4,4],[10,8]]. Check every coordinate and release both input tensors and the separate result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.lm3&lang=en&ref=main#line-1)

- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2590)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2590):**

  ```lm2
  tensor\utensil\ut_matmul(input_a input_b)
  ```

  **Implementation in header:** [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  Source: [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e277d14a04d4b4e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1250 (utensil: ut_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

  <a id="scenario-more_science_utensil_matrix_product"></a>
  **An Utensil matrix product**

  Multiply the 2×2 matrices [[1,2],[3,4]] and [[2,0],[1,2]], with elements stored by rows.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/tensors_utensil.lm2"

  UtensilMatrixProduct:
      return: int
      run:
          [2]int: shape := [2, 2]
          [4]float: av := [1, 2, 3, 4]
          [4]float: bv := [2, 0, 1, 2]
          [4]float: expected := [4, 4, 10, 8]
          @tensor\utensil\ut_tensor: a := tensor\ut_from_data(2 @shape[0] @av[0] UtensilNative\cpuDevice())
          @tensor\utensil\ut_tensor: b := tensor\ut_from_data(2 @shape[0] @bv[0] UtensilNative\cpuDevice())
          Standard\assert(a != 0 && b != 0)
          @tensor\utensil\ut_tensor: out := tensor\ut_matmul(a b)
          Standard\assert(out != 0)
          Standard\assert(out\shape\ndim = 2 && out\shape\shape[0] = 2 && out\shape\shape[1] = 2)
          int: i := 0
          while: i < 4
              Standard\assert(out\data[i] = expected[i])
              i := i + 1
          tensor\ut_free(out)
          tensor\ut_free(b)
          tensor\ut_free(a)
          Standard\puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  The product is [[4,4],[10,8]]. Check every coordinate and release both input tensors and the separate result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.lm3&lang=en&ref=main#line-1)

- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2197)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2197):**

  ```lm2
  tensor\utensil\ut_matmul_t(input_a input_b input_ta input_tb)
  ```

  **Implementation in header:** [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)

  Source: [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_adbce6f8dc6ef61d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1301 (utensil: ut_matmul_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)

<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `model`, `name` | Model and the desired input/output name. |
| `x`, `t`, `w`, `b` | Input tensor, weights and bias; affine computes a matrix product and adds bias across output coordinates. |
| `l`, `cache`, `training` | Layer, retained intermediates and training mode. |
| `callbak`, `data`, `kind` | Custom-layer callback, its data and operation kind. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L913)

  Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L913):**

  ```lm2
  tensor\mint\mt_affine(input_x input_w input_b)
  ```

  **Implementation in header:** [mint.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1249) · [LMX adapter: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)

  Source: [mint.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-222) · [LMX adapter: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897) · [mint.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-225) · [LMX adapter: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f23a2c432d8b3834).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:225 (mint: mt_affine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-225) · [LMX adapter: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)

- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L689)

  **Call shape [`mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L689):**

  ```lm2
  tensor\mint\mt_layer_debug_info(input_l)
  ```

  **Implementation in header:** [mint.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4187) · [LMX adapter: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)

  Source: [mint.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-392) · [LMX adapter: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ec3cfd4dd518c4ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:392 (mint: mt_layer_debug_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-392) · [LMX adapter: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)

- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L612)

  **Call shape [`mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L612):**

  ```lm2
  tensor\mint\mt_layer_kind_to_string(input_kind)
  ```

  <a id="worked-capi_6d1b16293d2ef2f6"></a>
  **LMX example · `mt_layer_kind_to_string`**

  Save the address returned by `mt_layer_kind_to_string` and check it before accessing the data.

  ```lm2
  const: @char: address := tensor\mint\mt_layer_kind_to_string(kind)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3621) · [LMX adapter: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)

  Source: [mint.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-391) · [LMX adapter: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6d1b16293d2ef2f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:391 (mint: mt_layer_kind_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-391) · [LMX adapter: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)

- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95)

  **Call shape [`mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95):**

  ```lm2
  tensor\mint\mt_model_get_output(input_model input_name)
  ```

  **Implementation in header:** [mint.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4105) · [LMX adapter: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)

  Source: [mint.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-383) · [LMX adapter: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8f68a748d7ba8213).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:383 (mint: mt_model_get_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-383) · [LMX adapter: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)

- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122)

  **Call shape [`mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122):**

  ```lm2
  tensor\mint\mt_model_run(input_model input_callbak input_data)
  ```

  **Implementation in header:** [mint.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4120) · [LMX adapter: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)

  Source: [mint.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-384) · [LMX adapter: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_40288704a13c54d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:384 (mint: mt_model_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-384) · [LMX adapter: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)

- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108)

  **Call shape [`mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108):**

  ```lm2
  tensor\mint\mt_model_set_input(input_model input_name input_t)
  ```

  **Implementation in header:** [mint.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4172) · [LMX adapter: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)

  Source: [mint.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-388) · [LMX adapter: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_12add7468f0c2c38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:388 (mint: mt_model_set_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-388) · [LMX adapter: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)

- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1538)

  stats and updates running_mean/running_var (EMA); training=false normalises with the running stats instead (eval/inference), matching nn.BatchNorm2d.

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1538):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
  ```

  **Implementation in header:** [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)

  Source: [utensil.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2389) · [LMX adapter: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518) · [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b32303707fde3df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2392 (utensil: ut_batchnorm2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)

<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `input`, `t`, `axis` | Tensor and reduction axis. |
| `keep_dims` | Keeps the reduced axis with size 1. |
| `reduce_op`, `init_val` | Callback combining two values and initial accumulator value. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L240)

  Find maximum values along dimensions

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L240):**

  ```lm2
  tensor\mint\mt_max(input_input input_axis input_keep_dims)
  ```

  <a id="worked-capi_e14346718031e20b"></a>
  **LMX example · `mt_max`**

  Save the address returned by `mt_max` and check it before accessing the data.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_max(input axis keep_dims)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2429) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  Source: [mint.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-260) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-261) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e14346718031e20b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:261 (mint: mt_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-261) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L253)

  Find mean values along dimensions

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L253):**

  ```lm2
  tensor\mint\mt_mean(input_input input_axis input_keep_dims)
  ```

  **Implementation in header:** [mint.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2433) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  Source: [mint.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-262) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-263) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_51a4568d2922a976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:263 (mint: mt_mean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-263) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L266)

  Find minimum values along dimensions

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L266):**

  ```lm2
  tensor\mint\mt_min(input_input input_axis input_keep_dims)
  ```

  **Implementation in header:** [mint.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2448) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  Source: [mint.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-264) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-265) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_955e8c53bd63686b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:265 (mint: mt_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-265) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L387)

  Generic reduce function

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L387):**

  ```lm2
  tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
  ```

  **Implementation in header:** [mint.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)

  Source: [mint.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-268) · [LMX adapter: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367) · [mint.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-269) · [LMX adapter: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f06cb40a7ade7d6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:269 (mint: mt_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-269) · [LMX adapter: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)

- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L279)

  Find sum values along dimensions

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L279):**

  ```lm2
  tensor\mint\mt_sum(input_input input_axis input_keep_dims)
  ```

  **Implementation in header:** [mint.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2809) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  Source: [mint.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-279) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-280) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_abcf1e70168650a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:280 (mint: mt_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-280) · [LMX adapter: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `shape`, `ndim` | Dimension array and axis count of a new tensor. |
| `value`, `values` | Common fill value or array of initial elements. |
| `t`, `model`, `l`, `c` | Tensor, model, layer or cache whose resources are released. |
| `dev` | Tensor-data storage device. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L698)

  **Call shape [`mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L698):**

  ```lm2
  tensor\mint\mt_model_free(input_model)
  ```

  **Implementation in header:** [mint.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3590) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)

  Source: [mint.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-382) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_84fa6a45c30c06f6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:382 (mint: mt_model_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-382) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)

- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31)

  Allocate tensor without value initialization

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31):**

  ```lm2
  tensor\mint\mt_tensor_alloc(input_shape input_ndim)
  ```

  **Implementation in header:** [mint.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3185) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

  Source: [mint.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-289) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-290) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_7b860fe894029519).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:290 (mint: mt_tensor_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-290) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63)

  Allocate tensor and fill the data with a consant value

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63):**

  ```lm2
  tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
  ```

  **Implementation in header:** [mint.h:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3199) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)

  Source: [mint.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-291) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48) · [mint.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-292) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3187fe68c01b575c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:292 (mint: mt_tensor_alloc_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-292) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)

- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43)

  Allocate tensor and fill the data with random values, ranging from 0 to 1

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43):**

  ```lm2
  tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
  ```

  **Implementation in header:** [mint.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3217) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

  Source: [mint.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-295) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-296) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5b685e55776bfcfb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:296 (mint: mt_tensor_alloc_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-296) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83)

  Allocate tensor and fill the data with a specified array of values

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83):**

  ```lm2
  tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
  ```

  **Implementation in header:** [mint.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3208) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)

  Source: [mint.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-293) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68) · [mint.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-294) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3f49313fce314214).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:294 (mint: mt_tensor_alloc_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-294) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)

- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L856)

  Free tensor

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L856):**

  ```lm2
  tensor\mint\mt_tensor_free(input_t)
  ```

  <a id="worked-capi_71ba831c07f927f5"></a>
  **LMX example · `mt_tensor_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      tensor\mint\mt_tensor_free(t)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mt_tensor_free`.

  **Implementation in header:** [mint.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3272) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-304) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-305) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_71ba831c07f927f5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:305 (mint: mt_tensor_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-305) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1263)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1263):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_alloc(input_c input_dev)
  ```

  **Implementation in header:** [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)

  Source: [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9455cd4b18870b14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2373 (utensil: ut_batchnorm2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)

- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2279)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2279):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)

  Source: [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e0f2c10238c9127).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2573 (utensil: ut_batchnorm2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)

- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2265)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2265):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_free(input_l)
  ```

  **Implementation in header:** [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)

  Source: [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256) · [utensil.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92d0513e387a6138).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2577 (utensil: ut_batchnorm2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)

<a id="family-data"></a>
### Data and serialization

**Arguments:** `filename` — Serialized-model filename for reading/writing by the selected operation.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13)

  **Call shape [`mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13):**

  ```lm2
  tensor\mint\mt_model_load(input_filename)
  ```

  **Implementation in header:** [mint.h:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3570) · [LMX adapter: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)

  Source: [mint.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-381) · [LMX adapter: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_a93e2069b73af6a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:381 (mint: mt_model_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-381) · [LMX adapter: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)

- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L679)

  Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L679):**

  ```lm2
  tensor\mint\mt_tensor_load_image(input_filename)
  ```

  <a id="worked-capi_2e17e0f214a978b2"></a>
  **LMX example · `mt_tensor_load_image`**

  Save the address returned by `mt_tensor_load_image` and check it before accessing the data.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_tensor_load_image(filename)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [mint.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3281) · [LMX adapter: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)

  Source: [mint.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-306) · [LMX adapter: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667) · [mint.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-308) · [LMX adapter: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2e17e0f214a978b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:308 (mint: mt_tensor_load_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-308) · [LMX adapter: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)

<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `l`, `d`, `dev` | LayerNorm state, last-axis size and parameter storage device. |
| `x`, `cache`, `c` | Input tensor and statistics cache for subsequent backward; `cache_free` releases it. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1278)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1278):**

  ```lm2
  tensor\utensil\ut_layernorm_alloc(input_d input_dev)
  ```

  <a id="worked-capi_8149f5151d020171"></a>
  **LMX example · `ut_layernorm_alloc`**

  Collect the inputs of `ut_layernorm_alloc` in one method description.

  ```lm2
  ReadUtLayernormAlloc:
      int: d
      tensor\utensil\ut_dev: dev
      return: tensor\utensil\ut_layernorm
      run:
          return: tensor\utensil\ut_layernorm_alloc(d dev)
  ```

  Calling `run` yields a `ut_layernorm` value that another method of the same input type can receive.

  **Implementation in header:** [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)

  Source: [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8149f5151d020171).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1430 (utensil: ut_layernorm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)

- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2387)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2387):**

  ```lm2
  tensor\utensil\ut_layernorm_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)

  Source: [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_458ae397d6beaa55).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1585 (utensil: ut_layernorm_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)

- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1708)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1708):**

  ```lm2
  tensor\utensil\ut_layernorm_forward(input_l input_x input_cache)
  ```

  **Implementation in header:** [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)

  Source: [utensil.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1445) · [LMX adapter: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693) · [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2fb3e217e8d528e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1446 (utensil: ut_layernorm_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)

- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2373)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2373):**

  ```lm2
  tensor\utensil\ut_layernorm_free(input_l)
  ```

  **Implementation in header:** [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)

  Source: [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364) · [utensil.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_57c2ad3a41a5a528).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1589 (utensil: ut_layernorm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)

<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `t`, `input` | Input tensor; `_inplace` forms modify its data. |
| `out`, `n` | Output array and element count in low-level forms. |
| `alpha` | Negative-part slope for LeakyReLU. |
| `axis`, `dim` | Softmax axis or last-dimension size in a vector form. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1361)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1361):**

  ```lm2
  tensor\utensil\ew_hardsigmoid(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_865df414a4cd29bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1149 (utensil: ew_hardsigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1372)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1372):**

  ```lm2
  tensor\utensil\ew_hardswish(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2d6ff3fb9a1a2678).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1152 (utensil: ew_hardswish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1394)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1394):**

  ```lm2
  tensor\utensil\ew_relu(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc68fae88512fecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1143 (utensil: ew_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1405)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1405):**

  ```lm2
  tensor\utensil\ew_relu6(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0ad7f5b083f9a609).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1146 (utensil: ew_relu6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1416)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1416):**

  ```lm2
  tensor\utensil\ew_sigmoid(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0c60b894c8c18922).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1137 (utensil: ew_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1427)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1427):**

  ```lm2
  tensor\utensil\ew_tanh(input_out input_a input_n)
  ```

  **Implementation in header:** [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  Source: [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c105a1a0a4fdc4f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1140 (utensil: ew_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139)

  Leaky relu

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139):**

  ```lm2
  tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
  ```

  **Implementation in header:** [mint.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1869) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)

  Source: [mint.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-250) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127) · [mint.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-251) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_9c8d1033dfe4b583).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:251 (mint: mt_leaky_relu_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-251) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)

- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L823)

  Relu activation function, in-place version.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L823):**

  ```lm2
  tensor\mint\mt_relu_inplace(input_t)
  ```

  <a id="worked-capi_2fee9d9ad6b51807"></a>
  **LMX example · `mt_relu_inplace`**

  Count calls to `mt_relu_inplace` while processing the next item.

  ```lm2
  if: hasItem
      tensor\mint\mt_relu_inplace(t)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [mint.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2719) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-271) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-272) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2fee9d9ad6b51807).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:272 (mint: mt_relu_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-272) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L834)

  Sigmoid activation function, in-place version.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L834):**

  ```lm2
  tensor\mint\mt_sigmoid_inplace(input_t)
  ```

  **Implementation in header:** [mint.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2771) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  Source: [mint.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-273) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-274) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0adfb184da699e0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:274 (mint: mt_sigmoid_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-274) · [LMX adapter: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L180)

  softmax

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L180):**

  ```lm2
  tensor\mint\mt_softmax(input_input input_axis)
  ```

  **Implementation in header:** [mint.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2780) · [LMX adapter: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)

  Source: [mint.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-275) · [LMX adapter: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167) · [mint.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-276) · [LMX adapter: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_629e7060c7e095e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:276 (mint: mt_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-276) · [LMX adapter: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)

- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2501)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2501):**

  ```lm2
  tensor\utensil\ut_hardsigmoid(input_a)
  ```

  **Implementation in header:** [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba790c753ff5b3f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1207 (utensil: ut_hardsigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2510)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2510):**

  ```lm2
  tensor\utensil\ut_hardswish(input_a)
  ```

  **Implementation in header:** [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e65bfe2bdcff6716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1208 (utensil: ut_hardswish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2528)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2528):**

  ```lm2
  tensor\utensil\ut_relu(input_a)
  ```

  **Implementation in header:** [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0311d7424c879691).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1205 (utensil: ut_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2537)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2537):**

  ```lm2
  tensor\utensil\ut_relu6(input_a)
  ```

  **Implementation in header:** [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b06f42dcac6781d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1206 (utensil: ut_relu6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2546)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2546):**

  ```lm2
  tensor\utensil\ut_sigmoid(input_a)
  ```

  **Implementation in header:** [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ca8baa0b3489ccb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1203 (utensil: ut_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1967)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1967):**

  ```lm2
  tensor\utensil\ut_softmax(input_t input_dim)
  ```

  **Implementation in header:** [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)

  Source: [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6b31a9e74566d319).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2739 (utensil: ut_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)

- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2555)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2555):**

  ```lm2
  tensor\utensil\ut_tanh(input_a)
  ```

  **Implementation in header:** [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  Source: [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_702e99d31a2cff30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1204 (utensil: ut_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L318)

  Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L318):**

  ```lm2
  tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
  ```

  **Implementation in header:** [mint.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-765) · [LMX adapter: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)

  Source: [mint.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-216) · [LMX adapter: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302) · [mint.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-219) · [LMX adapter: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e7e7b4bb34eabf47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:219 (mint: mt_adaptive_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-219) · [LMX adapter: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)

- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L340)

  Average pooling

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L340):**

  ```lm2
  tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
  ```

  **Implementation in header:** [mint.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1269) · [LMX adapter: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)

  Source: [mint.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-226) · [LMX adapter: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323) · [mint.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-227) · [LMX adapter: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8766bad795ecbff4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:227 (mint: mt_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-227) · [LMX adapter: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)

- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L562)

  Convolution 2d

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L562):**

  ```lm2
  tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
  ```

  **Implementation in header:** [mint.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1520) · [LMX adapter: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)

  Source: [mint.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-231) · [LMX adapter: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539) · [mint.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-232) · [LMX adapter: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6a205b43351af0cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:232 (mint: mt_convolve_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-232) · [LMX adapter: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)

- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L893)

  Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L893):**

  ```lm2
  tensor\mint\mt_global_avg_pool_2d(input_x)
  ```

  **Implementation in header:** [mint.h:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1696) · [LMX adapter: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)

  Source: [mint.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-239) · [LMX adapter: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882) · [mint.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-241) · [LMX adapter: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_c17d632f5a0cfc8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:241 (mint: mt_global_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-241) · [LMX adapter: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)

- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L362)

  This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L362):**

  ```lm2
  tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
  ```

  **Implementation in header:** [mint.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2204) · [LMX adapter: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)

  Source: [mint.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2195) · [LMX adapter: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344) · [mint.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-258) · [LMX adapter: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d437989e58b19361).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:258 (mint: mt_maxpool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-258) · [LMX adapter: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)

- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2059)

  (padding counts as zero, matching PyTorch's count_include_pad=True default)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2059):**

  ```lm2
  tensor\utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
  ```

  **Implementation in header:** [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

  Source: [utensil.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2689) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041) · [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_34f7cef6fb928adb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2691 (utensil: ut_avgpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2102)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2102):**

  ```lm2
  tensor\utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Implementation in header:** [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)

  Source: [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ee8ebacd9ad53d8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1636 (utensil: ut_col2im)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)

- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1183)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1183):**

  ```lm2
  tensor\utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
  ```

  **Implementation in header:** [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)

  Source: [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_557e3be547b1ed3f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1676 (utensil: ut_conv1d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)

- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2306)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2306):**

  ```lm2
  tensor\utensil\ut_conv1d_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)

  Source: [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0d8abb8b15a44573).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1768 (utensil: ut_conv1d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)

- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1580)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1580):**

  ```lm2
  tensor\utensil\ut_conv1d_forward(input_l input_x input_cache)
  ```

  **Implementation in header:** [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)

  Source: [utensil.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1684) · [LMX adapter: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566) · [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3eddd40cbd8da0e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1685 (utensil: ut_conv1d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)

- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2293)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2293):**

  ```lm2
  tensor\utensil\ut_conv1d_free(input_l)
  ```

  **Implementation in header:** [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)

  Source: [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284) · [utensil.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_47ec9aefa7976e52).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1772 (utensil: ut_conv1d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)

- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1132)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1132):**

  ```lm2
  tensor\utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Implementation in header:** [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

  Source: [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fe64cd1b5f868859).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2023 (utensil: ut_conv2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2333)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2333):**

  ```lm2
  tensor\utensil\ut_conv2d_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)

  Source: [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_420418002bd240ae).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2196 (utensil: ut_conv2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)

- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1622)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1622):**

  ```lm2
  tensor\utensil\ut_conv2d_forward(input_l input_x input_cache)
  ```

  **Implementation in header:** [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)

  Source: [utensil.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2032) · [LMX adapter: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608) · [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b77568783e1ab562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2033 (utensil: ut_conv2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)

- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2320)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2320):**

  ```lm2
  tensor\utensil\ut_conv2d_free(input_l)
  ```

  **Implementation in header:** [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)

  Source: [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311) · [utensil.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7ec4c9b337a87d2c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2201 (utensil: ut_conv2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)

- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1158)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1158):**

  ```lm2
  tensor\utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Implementation in header:** [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)

  Source: [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_118ec78122f0629f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2213 (utensil: ut_dwconv2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)

- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2359)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2359):**

  ```lm2
  tensor\utensil\ut_dwconv2d_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)

  Source: [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cfc95059a5a34f0b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2361 (utensil: ut_dwconv2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)

- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1664)

  filter (no cross-channel mixing) -- the depthwise half of a depthwise- separable conv; follow with a 1x1 ut_conv2d for the pointwise half.

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1664):**

  ```lm2
  tensor\utensil\ut_dwconv2d_forward(input_l input_x input_cache)
  ```

  **Implementation in header:** [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)

  Source: [utensil.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2221) · [LMX adapter: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649) · [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fcf75e38df77fecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2224 (utensil: ut_dwconv2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)

- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2346)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2346):**

  ```lm2
  tensor\utensil\ut_dwconv2d_free(input_l)
  ```

  **Implementation in header:** [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)

  Source: [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338) · [utensil.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e9fd67eabb07f27e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2365 (utensil: ut_dwconv2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)

- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2719)

  ========================================================= Pooling =========================================================

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2719):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d(input_x)
  ```

  <a id="worked-capi_5c1951294be48454"></a>
  **LMX example · `ut_global_avgpool2d`**

  Save the address returned by `ut_global_avgpool2d` and check it before accessing the data.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_global_avgpool2d(x)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  only needs H,W, which the caller already has from x's own shape.

  </details>

  **Implementation in header:** [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)

  Source: [utensil.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2582) · [LMX adapter: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708) · [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5c1951294be48454).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2588 (utensil: ut_global_avgpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)

- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2072)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2072):**

  ```lm2
  tensor\utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
  ```

  **Implementation in header:** [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

  Source: [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_671ce4019116b561).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1598 (utensil: ut_im2col)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2156)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2156):**

  ```lm2
  tensor\utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
  ```

  **Implementation in header:** [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)

  Source: [utensil.h:2642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2642) · [LMX adapter: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136) · [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e8dccb2903cea976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2643 (utensil: ut_maxpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)

- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2454)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2454):**

  ```lm2
  tensor\utensil\ut_maxpool2d_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)

  Source: [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2da7a865648580f4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2684 (utensil: ut_maxpool2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | LSTM state, input/hidden widths and device. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Single-step/sequence input and initial/previous hidden and cell states. |
| `h_n`, `c_n`, `c_out` | Final sequence states or the step’s new cell state. |
| `cache`, `c` | Retained backward intermediates; the respective `cache_free` operations release them. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1225)

  ========================================================= LSTM ========================================================= Vanilla single-layer LSTM. The two big matmuls per step (x@W_ih, h@W_hh) go through ut_matmul, so they run on whichever device the weights/inputs are on; the gating nonlinearities and state update are a plain CPU loop, the same way conv1d/conv2d finish their bias-add and layernorm/batchnorm2d compute their statistics. Stacking layers or running bidirectionally is left to the caller — wire two ut_lstm instances together.

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1225):**

  ```lm2
  tensor\utensil\ut_lstm_alloc(input_in input_hidden input_dev)
  ```

  **Implementation in header:** [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)

  Source: [utensil.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1777) · [LMX adapter: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208) · [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59216c3c357f44e1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1787 (utensil: ut_lstm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)

- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2427)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2427):**

  ```lm2
  tensor\utensil\ut_lstm_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)

  Source: [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419) · [utensil.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7bc12295fea6f554).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1931 (utensil: ut_lstm_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)

- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1865)

  cache may be NULL for an inference-only pass (no per-step gate state is kept, same as passing NULL to any other layer's _forward in this file). Returns h_seq [T,B,hidden]; writes the final state into *h_n/*c_n if given (both freshly owned tensors the caller must free).

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1865):**

  ```lm2
  tensor\utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
  ```

  **Implementation in header:** [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)

  Source: [utensil.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1941) · [LMX adapter: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840) · [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a4d096f293fd92fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1946 (utensil: ut_lstm_forward_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)

- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2414)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2414):**

  ```lm2
  tensor\utensil\ut_lstm_free(input_l)
  ```

  <a id="worked-capi_92ec5eff87bb8ad3"></a>
  **LMX example · `ut_lstm_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      tensor\utensil\ut_lstm_free(l)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ut_lstm_free`.

  **Implementation in header:** [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)

  Source: [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405) · [utensil.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92ec5eff87bb8ad3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1936 (utensil: ut_lstm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)

- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2440)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2440):**

  ```lm2
  tensor\utensil\ut_lstm_seq_cache_free(input_c)
  ```

  **Implementation in header:** [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)

  Source: [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432) · [utensil.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9825136145cf75b9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2013 (utensil: ut_lstm_seq_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)

- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1835)

  state into *c_out:[B,hidden] (required; caller owns the returned tensor and typically feeds it back in as c_prev on the next step).

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1835):**

  ```lm2
  tensor\utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
  ```

  **Implementation in header:** [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)

  Source: [utensil.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1801) · [LMX adapter: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813) · [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8122b140bc2822c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1804 (utensil: ut_lstm_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `l` | Linear layer containing a weight matrix and bias. |
| `x` | Input tensor whose last dimension matches the layer’s input width; the result has the layer’s output width. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1725)

  out = x @ W + bias

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1725):**

  ```lm2
  tensor\utensil\ut_linear_forward(input_l input_x)
  ```

  <a id="worked-capi_8f9847aea7bbb0c2"></a>
  **LMX example · `ut_linear_forward`**

  Save the address returned by `ut_linear_forward` and check it before accessing the data.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_linear_forward(l x)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)

  Source: [utensil.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1337) · [LMX adapter: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713) · [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8f9847aea7bbb0c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1339 (utensil: ut_linear_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2652)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2652):**

  ```lm2
  tensor\utensil\ut_mse(input_pred input_target input_grad_in)
  ```

  **Implementation in header:** [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)

  Source: [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_39f1c95ba963d9cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2808 (utensil: ut_mse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)

- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L534)

  Perform instance normalization

  **Build requirements**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  **Call shape [`mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L534):**

  ```lm2
  tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
  ```

  **Implementation in header:** [mint.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1812) · [LMX adapter: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)

  Source: [mint.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-247) · [LMX adapter: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517) · [mint.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-248) · [LMX adapter: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5ddf7975f330e3f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:248 (mint: mt_instance_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-248) · [LMX adapter: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)

- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1473)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1473):**

  ```lm2
  tensor\utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
  ```

  **Implementation in header:** [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)

  Source: [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e73600adbdf136ec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2879 (utensil: ut_adam_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)

- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2251)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2251):**

  ```lm2
  tensor\utensil\ut_adam_free(input_o)
  ```

  **Implementation in header:** [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)

  Source: [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_aa9ef598a469c5a3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2924 (utensil: ut_adam_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)

- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1489)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1489):**

  ```lm2
  tensor\utensil\ut_adam_step(input_o input_clip)
  ```

  **Implementation in header:** [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)

  Source: [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e39a0f2c0dd62a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2898 (utensil: ut_adam_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)

- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2131)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2131):**

  ```lm2
  tensor\utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Implementation in header:** [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)

  Source: [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4da17210055bc61b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2713 (utensil: ut_avgpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)

- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1513)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1513):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)

  Source: [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_95f7ded0bddf847a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2497 (utensil: ut_batchnorm2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)

- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1561)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1561):**

  ```lm2
  tensor\utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)

  Source: [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8b44ac173c4d995f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1723 (utensil: ut_conv1d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)

- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1603)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1603):**

  ```lm2
  tensor\utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)

  Source: [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_502e0fcc8455fd43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2110 (utensil: ut_conv2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)

- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1935)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1935):**

  ```lm2
  tensor\utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
  ```

  **Implementation in header:** [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)

  Source: [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_856e80e7a2f7330e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2784 (utensil: ut_cross_entropy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)

- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1644)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1644):**

  ```lm2
  tensor\utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)

  Source: [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4d4dbabf530717a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2283 (utensil: ut_dwconv2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)

- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
  ```

  **Implementation in header:** [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)

  Source: [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c242de238dfd36b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2615 (utensil: ut_global_avgpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)

- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1688)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1688):**

  ```lm2
  tensor\utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)

  Source: [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2c490674af9c2e3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1526 (utensil: ut_layernorm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)

- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1747)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1747):**

  ```lm2
  tensor\utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
  ```

  **Implementation in header:** [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)

  Source: [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6eb76c8d41b7d9f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1362 (utensil: ut_linear_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)

- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1781)

  zeroed [B,hidden] tensor at the last step of a sequence). Accumulates into dW_ih/dW_hh/db (caller-owned accumulators, like every other _backward in this file); writes fresh *dx/*dh_prev/*dc_prev.

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1781):**

  ```lm2
  tensor\utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
  ```

  **Implementation in header:** [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)

  Source: [utensil.h:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1859) · [LMX adapter: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752) · [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_86807652916e09e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1864 (utensil: ut_lstm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)

- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1808)

  timestep (zero everywhere except where h_t is actually consumed — e.g. only the last slice populated for a many-to-one classifier that reads h_n). Accumulates into dW_ih/dW_hh/db; returns dx_seq [T,B,in].

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1808):**

  ```lm2
  tensor\utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
  ```

  **Implementation in header:** [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)

  Source: [utensil.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1981) · [LMX adapter: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786) · [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a6c1bf189d0b1acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1985 (utensil: ut_lstm_backward_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)

- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1882)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1882):**

  ```lm2
  tensor\utensil\ut_maxpool2d_backward(input_cache input_grad_out)
  ```

  **Implementation in header:** [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)

  Source: [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba29f2833046dda4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2675 (utensil: ut_maxpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)

- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2625)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2625):**

  ```lm2
  tensor\utensil\ut_relu6_backward(input_grad_out input_fwd_input)
  ```

  **Implementation in header:** [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

  Source: [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7415e2194fd7b8de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1409 (utensil: ut_relu6_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2635)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2635):**

  ```lm2
  tensor\utensil\ut_relu_backward(input_grad_out input_fwd_input)
  ```

  **Implementation in header:** [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

  Source: [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_971eb252d9239dbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1390 (utensil: ut_relu_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1447)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1447):**

  ```lm2
  tensor\utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
  ```

  **Implementation in header:** [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)

  Source: [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5512d57b6417827d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2826 (utensil: ut_sgd_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)

- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2468)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2468):**

  ```lm2
  tensor\utensil\ut_sgd_free(input_o)
  ```

  <a id="worked-capi_3272f0466d3f1099"></a>
  **LMX example · `ut_sgd_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      tensor\utensil\ut_sgd_free(o)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ut_sgd_free`.

  **Implementation in header:** [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

  Source: [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3272f0466d3f1099).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2869 (utensil: ut_sgd_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1898)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1898):**

  ```lm2
  tensor\utensil\ut_sgd_step(input_o input_clip)
  ```

  **Implementation in header:** [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)

  Source: [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c74cadd544333d6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2849 (utensil: ut_sgd_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)

- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2478)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2478):**

  ```lm2
  tensor\utensil\ut_sgd_zero(input_o)
  ```

  **Implementation in header:** [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

  Source: [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c623ee54b426341b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2844 (utensil: ut_sgd_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

<a id="example-capi_39f1c95ba963d9cb"></a>
### LMX example · `ut_mse`

The prediction tensor holds 1 and 3 and the target holds 1 and 1. Request the mean squared error, passing a null gradient pointer.

```lm2
MeanSquareLoss:
    @tensor\utensil\ut_tensor: prediction
    @tensor\utensil\ut_tensor: target
    @tensor\utensil\ut_tensor: gradient
    return: float
    run:
        return: tensor\utensil\ut_mse(prediction target gradient)
```

The squared differences are 0 and 4. Their mean is 2.

[`ut_mse`](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_39f1c95ba963d9cb) · [Reference inputs](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L59) · [Call check](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L74)

**Practical examples**

- [An Utensil matrix product](../../docs/core_catalog/bindings/help/tensors_utensil.md#scenario-more_science_utensil_matrix_product)

<a id="purpose-utilities"></a>
## Random-value generation

| Arguments | Meaning and use |
| --- | --- |
| `ndim`, `dim` | Axis count and dimensions of the tensor to create. |
| `mean`, `stddev` | Normal-distribution mean and standard deviation. |
| `dev` | Result storage device. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1247)

  **Build requirements**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Call shape [`ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1247):**

  ```lm2
  tensor\utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
  ```

  <a id="worked-capi_b6beaacb0d6c64bb"></a>
  **LMX example · `ut_randn`**

  Save the address returned by `ut_randn` and check it before accessing the data.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_randn(ndim dim mean stddev dev)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)

  Source: [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)

  [Full method reference](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b6beaacb0d6c64bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1007 (utensil: ut_randn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)

[All operator groups](../operators.en.md)
