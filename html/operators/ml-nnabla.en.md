# Neural-network computation

Neural-network computation — the NNabla C Runtime library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\nnabla`.

Prepare the context, input tensors and storage before executing a network and reading its outputs. Individual operations use function contexts; serialized-network format and tensor parameters are specified separately.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| NNabla C Runtime | [Help](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L2014) | Executes NNabla networks with explicit tensors and function contexts. |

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

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2496)

  Allocate Flip local context

  **Call shape [`allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2496):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_flip_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [flip.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-38)

  Source: [flip.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/flip.c#L37) · [functions.h:2714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2714)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_36991db850eabe56).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_flip_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2715)

- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2502)

  @}

  **Call shape [`allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2502):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_identity_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identity.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-35)

  Source: [identity.c:34](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/identity.c#L34) · [functions.h:2254](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2254)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_392539d46c2ad35a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_identity_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2260)

- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2520)

  @}

  **Call shape [`allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2520):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-36)

  Source: [matrix_diag.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag.c#L35) · [functions.h:2811](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2811)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_acefa5d7f14cdfc5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_matrix_diag_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2817)

- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2526)

  @}

  **Call shape [`allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2526):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag_part.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-36)

  Source: [matrix_diag_part.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag_part.c#L35) · [functions.h:2824](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2824)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_52265642c0302fbe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_matrix_diag_part_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2830)

- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2646)

  Allocate Shift local context

  **Call shape [`allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2646):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_shift_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-45)

  Source: [shift.c:44](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/shift.c#L44) · [functions.h:2741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2741)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_65b0fe3483d46ad5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_shift_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2742)

- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3240)

  Free Flip local context

  **Call shape [`free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3240):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_flip_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [flip.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-72)

  Source: [functions.h:2717](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2717) · [functions.h:2718](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2718)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b4aaf2256969bab9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_flip_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2718)

- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3246)

  Free Identity local context

  **Call shape [`free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3246):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_identity_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identity.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-70)

  Source: [functions.h:2262](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2262) · [functions.h:2263](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2263)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_60ed00a04facc59f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_identity_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2263)

- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3264)

  Free MatrixDiag local context

  **Call shape [`free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3264):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_matrix_diag_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-77)

  Source: [functions.h:2819](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2819) · [functions.h:2820](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2820)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b337257f9077ac3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_matrix_diag_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2820)

- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3270)

  Free MatrixDiagPart local context

  **Call shape [`free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3270):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag_part.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-77)

  Source: [functions.h:2832](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2832) · [functions.h:2833](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2833)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ce4854e8aef1266e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_matrix_diag_part_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2833)

- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3390)

  Free Shift local context

  **Call shape [`free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3390):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_shift_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-102)

  Source: [functions.h:2744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2744) · [functions.h:2745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2745)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2c523d04c5c03512).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_shift_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2745)

- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2144)

  **Call shape [`lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2144):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(input_context input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnb_checked.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=en#line-126)

  Source: [lmx_nnabla_nnb.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8c3c01553218f5c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Shapes and axis permutations

A shape specifies axis sizes. Permutation changes their order; reshape supplies another shape with a compatible element count. Concatenation and slicing use an explicitly selected axis.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3408)

  Free Slice local context

  **Call shape [`free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3408):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_slice_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [slice.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-94)

  Source: [functions.h:2574](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2574) · [functions.h:2575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2575)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2d48eaa9a8a26d7b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_slice_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2575)

- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2664)

  Allocate Slice local context

  **Call shape [`allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2664):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_slice_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [slice.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-39)

  Source: [slice.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/slice.c#L38) · [functions.h:2571](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2571)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6ed5d0d6d85158e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_slice_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2572)

- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2442)

  Allocate Concatenate local context

  **Call shape [`allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2442):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_concatenate_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [concatenate.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-39)

  Source: [concatenate.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/concatenate.c#L38) · [functions.h:2512](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2512)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_93d71af56bc1c8e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_concatenate_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2513)

- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2580)

  Allocate Pad local context

  **Call shape [`allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2580):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pad_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-40)

  Source: [pad.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/pad.c#L39) · [functions.h:2600](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2600)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5494789656642022).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_pad_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2601)

- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2628)

  Allocate Reshape local context

  **Call shape [`allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2628):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_reshape_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [reshape.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-38)

  Source: [reshape.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/reshape.c#L37) · [functions.h:2783](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2783)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7a936bd22f3e9ffe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_reshape_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2784)

- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2676)

  Allocate Split local context

  **Call shape [`allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2676):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_split_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [split.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-40)

  Source: [split.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/split.c#L39) · [functions.h:2531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2531)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8d512ac152f0adff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_split_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2532)

- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2682)

  Allocate Stack local context

  **Call shape [`allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2682):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_stack_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stack.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-39)

  Source: [stack.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/stack.c#L38) · [functions.h:2550](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2550)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_161513a1a42f5ec1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_stack_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2551)

- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2718)

  Allocate Transpose local context

  **Call shape [`allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2718):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_transpose_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [transpose.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-41)

  Source: [transpose.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/transpose.c#L40) · [functions.h:2619](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2619)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_840f13c0dc093370).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_transpose_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2620)

- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L2814)

  Exec Concatenate

  **Call shape [`exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L2814):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_concatenate(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [concatenate.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-96)

  Source: [functions.h:2518](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2518) · [functions.h:2519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2519)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7cc570286eb08c33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_concatenate](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2519)

- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L3000)

  Exec Reshape

  **Call shape [`exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L3000):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_reshape(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [reshape.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-89)

  Source: [functions.h:2789](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2789) · [functions.h:2790](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2790)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8c37f9962ab6d4f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_reshape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2790)

- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L3036)

  Exec Slice

  **Call shape [`exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L3036):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_slice(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [slice.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=en#line-106)

  Source: [functions.h:2577](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2577) · [functions.h:2578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2578)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b99bffc782babe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_slice](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2578)

- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L3048)

  Exec Split

  **Call shape [`exec_split`](../../docs/core_catalog/bindings/ml.lm2#L3048):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_split(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [split.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-81)

  Source: [functions.h:2537](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2537) · [functions.h:2538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2538)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_24f46ad650854baa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_split](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2538)

- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L3054)

  Exec Stack

  **Call shape [`exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L3054):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_stack(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stack.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-78)

  Source: [functions.h:2556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2556) · [functions.h:2557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2557)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a684a1779518f0ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_stack](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2557)

- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L3090)

  Exec Transpose

  **Call shape [`exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L3090):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_transpose(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [transpose.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-105)

  Source: [functions.h:2625](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2625) · [functions.h:2626](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2626)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0af84a6406c702bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_transpose](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2626)

- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3186)

  Free Concatenate local context

  **Call shape [`free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3186):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_concatenate_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [concatenate.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=en#line-83)

  Source: [functions.h:2515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2515) · [functions.h:2516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2516)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_540975d1520f0e66).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_concatenate_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2516)

- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3324)

  Free Pad local context

  **Call shape [`free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3324):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pad_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pad.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-90)

  Source: [functions.h:2603](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2603) · [functions.h:2604](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2604)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94f3c3a568f8127f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_pad_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2604)

- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3372)

  Free Reshape local context

  **Call shape [`free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3372):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_reshape_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [reshape.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=en#line-83)

  Source: [functions.h:2786](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2786) · [functions.h:2787](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2787)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a23c07afc8727176).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_reshape_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2787)

- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3420)

  Free Split local context

  **Call shape [`free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3420):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_split_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [split.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=en#line-73)

  Source: [functions.h:2534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2534) · [functions.h:2535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2535)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_894a4b745a7b23c4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_split_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2535)

- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3426)

  Free Stack local context

  **Call shape [`free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3426):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_stack_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stack.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=en#line-70)

  Source: [functions.h:2553](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2553) · [functions.h:2554](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2554)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b8f18d0f0f8e3606).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_stack_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2554)

- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3462)

  Free Transpose local context

  **Call shape [`free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3462):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_transpose_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [transpose.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=en#line-92)

  Source: [functions.h:2622](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2622) · [functions.h:2623](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2623)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_748c575bd0a6336b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_transpose_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2623)

<a id="purpose-arithmetic"></a>
## Elementwise and matrix calculations

Element-wise operations match values by coordinates. Matrix multiplication sums products along the inner axis; the selected operation determines dimension compatibility.


<a id="family-nn-pointwise"></a>
### Element-wise operations

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2358)

  @}

  **Call shape [`allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2358):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_abs_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [abs.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-39)

  Source: [abs.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/abs.c#L38) · [functions.h:2215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2215)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5053ff09decb8782).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_abs_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2221)

- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2364)

  Allocate Add2 local context

  **Call shape [`allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2364):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_add2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-28)

  Source: [add2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add2.c#L27) · [functions.h:1414](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9ec1a82c1083b50d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_add2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1415)

- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2370)

  Allocate AddScalar local context

  **Call shape [`allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2370):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add_scalar.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-29)

  Source: [add_scalar.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add_scalar.c#L28) · [functions.h:1555](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1555)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3d0e2bc3ff24ae3e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_add_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1556)

- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2472)

  Allocate Div2 local context

  **Call shape [`allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2472):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_div2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [div2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-28)

  Source: [div2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/div2.c#L27) · [functions.h:1516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd05833c327893a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_div2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1517)

- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2490)

  @}

  **Call shape [`allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2490):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_exp_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [exp.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-38)

  Source: [exp.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/exp.c#L37) · [functions.h:2228](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2228)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_435073533d505420).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_exp_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2234)

- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2514)

  @}

  **Call shape [`allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2514):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_log_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [log.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-37)

  Source: [log.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/log.c#L36) · [functions.h:2241](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2241)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_fc0494b0ecfa5eb2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_log_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2247)

- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2538)

  @}

  **Call shape [`allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2538):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_maximum2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-26)

  Source: [maximum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum2.c#L25) · [functions.h:1698](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1698)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b02b6363d60098f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_maximum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1704)

- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2544)

  Allocate MaximumScalar local context

  **Call shape [`allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2544):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-26)

  Source: [maximum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum_scalar.c#L25) · [functions.h:1741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1741)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5518bb03eb4b9013).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_maximum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1742)

- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2556)

  @}

  **Call shape [`allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2556):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_minimum2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-26)

  Source: [minimum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum2.c#L25) · [functions.h:1685](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1685)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_09ed25762606e064).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_minimum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1691)

- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2562)

  Allocate MinimumScalar local context

  **Call shape [`allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2562):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-26)

  Source: [minimum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum_scalar.c#L25) · [functions.h:1722](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1722)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d6f7942b84dfb584).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_minimum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1723)

- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2568)

  Allocate Mul2 local context

  **Call shape [`allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2568):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mul2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul2.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-29)

  Source: [mul2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul2.c#L28) · [functions.h:1484](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1484)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a07566dda4c12aa2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_mul2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1485)

- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2574)

  Allocate MulScalar local context

  **Call shape [`allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2574):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul_scalar.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-28)

  Source: [mul_scalar.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul_scalar.c#L27) · [functions.h:1575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1575)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_123240844b994c0c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_mul_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1576)

- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2586)

  Allocate Pow2 local context

  **Call shape [`allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2586):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pow2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-26)

  Source: [pow2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow2.c#L25) · [functions.h:1535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1023a08d5cc1ee44).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_pow2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1536)

- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2592)

  Allocate PowScalar local context

  **Call shape [`allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2592):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-26)

  Source: [pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow_scalar.c#L25) · [functions.h:1595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1595)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3198bc7f2fe9668a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1596)

- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2604)

  Allocate RDivScalar local context

  **Call shape [`allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2604):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_div_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-26)

  Source: [r_div_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_div_scalar.c#L25) · [functions.h:1633](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1633)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d98103235d3fe925).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_r_div_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1634)

- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2610)

  Allocate RPowScalar local context

  **Call shape [`allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2610):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_pow_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-26)

  Source: [r_pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_pow_scalar.c#L25) · [functions.h:1652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1652)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_00f287e4c6a37d88).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_r_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1653)

- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2616)

  Allocate RSubScalar local context

  **Call shape [`allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2616):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_sub_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-26)

  Source: [r_sub_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_sub_scalar.c#L25) · [functions.h:1614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1614)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f6199dd4e96cd374).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_r_sub_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1615)

- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2634)

  @}

  **Call shape [`allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2634):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_round_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [round.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-37)

  Source: [round.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/round.c#L36) · [functions.h:2287](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2287)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d0aaf1cdda55847f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_round_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2293)

- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2658)

  Allocate Sign local context

  **Call shape [`allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2658):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sign_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sign.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-26)

  Source: [sign.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/sign.c#L25) · [functions.h:1677](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1677)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b54a518fb8afdbd1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_sign_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1678)

- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2688)

  Allocate Sub2 local context

  **Call shape [`allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2688):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sub2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sub2.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-29)

  Source: [sub2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/sub2.c#L28) · [functions.h:1465](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1465)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_99b20dbb724da28a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_sub2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1466)

- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L2730)

  Exec Abs

  **Call shape [`exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L2730):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_abs(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [abs.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-82)

  Source: [functions.h:2226](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2226) · [functions.h:2227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2227)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7086e769364ea4bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_abs](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2227)

- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L2736)

  Exec Add2

  **Call shape [`exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L2736):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_add2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add2.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-80)

  Source: [functions.h:1420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1420) · [functions.h:1421](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1421)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_282e273706882684).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_add2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1421)

- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2742)

  Exec AddScalar

  **Call shape [`exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2742):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_add_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add_scalar.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-69)

  Source: [functions.h:1561](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1561) · [functions.h:1562](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1562)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1def07b87fadd859).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_add_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1562)

- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L2844)

  Exec Div2

  **Call shape [`exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L2844):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_div2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [div2.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-78)

  Source: [functions.h:1522](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1522) · [functions.h:1523](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1523)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_449b35d5af6a5bfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_div2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1523)

- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L2862)

  Exec Exp

  **Call shape [`exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L2862):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_exp(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [exp.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-81)

  Source: [functions.h:2239](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2239) · [functions.h:2240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2240)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ced020ad915caba8).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_exp](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2240)

- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L2886)

  Exec Log

  **Call shape [`exec_log`](../../docs/core_catalog/bindings/ml.lm2#L2886):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_log(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [log.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-80)

  Source: [functions.h:2252](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2252) · [functions.h:2253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2253)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_23fbc208d4c2274d).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_log](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2253)

- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L2910)

  Exec Maximum2

  **Call shape [`exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L2910):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_maximum2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-58)

  Source: [functions.h:1709](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1709) · [functions.h:1710](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1710)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_83ed4eaf01ca6c88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_maximum2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1710)

- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2916)

  Exec MaximumScalar

  **Call shape [`exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2916):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_maximum_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-56)

  Source: [functions.h:1747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1747) · [functions.h:1748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1748)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_734d8e4cf305d6a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_maximum_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1748)

- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L2928)

  Exec Minimum2

  **Call shape [`exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L2928):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_minimum2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-58)

  Source: [functions.h:1696](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1696) · [functions.h:1697](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1697)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9bd220bceeb570ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_minimum2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1697)

- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2934)

  Exec MinimumScalar

  **Call shape [`exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2934):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_minimum_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-56)

  Source: [functions.h:1728](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1728) · [functions.h:1729](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1729)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_eb5e6aa8b44ec3c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_minimum_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1729)

- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L2940)

  Exec Mul2

  **Call shape [`exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L2940):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mul2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-79)

  Source: [functions.h:1490](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1490) · [functions.h:1491](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1491)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1d897cd503289f85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_mul2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1491)

- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2946)

  Exec MulScalar

  **Call shape [`exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2946):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mul_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul_scalar.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-74)

  Source: [functions.h:1581](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1581) · [functions.h:1582](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1582)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bdc2e9efd03a3ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_mul_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1582)

- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L2958)

  Exec Pow2

  **Call shape [`exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L2958):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pow2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-58)

  Source: [functions.h:1541](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1541) · [functions.h:1542](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1542)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_698f22ad4c64d7a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_pow2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1542)

- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2964)

  Exec PowScalar

  **Call shape [`exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2964):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pow_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-56)

  Source: [functions.h:1601](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1601) · [functions.h:1602](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1602)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9f37e5d84d429d91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_pow_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1602)

- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2976)

  Exec RDivScalar

  **Call shape [`exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2976):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_div_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_div_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-56)

  Source: [functions.h:1639](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1639) · [functions.h:1640](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1640)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_63a0453383b93ed3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_r_div_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1640)

- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2982)

  Exec RPowScalar

  **Call shape [`exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2982):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_pow_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_pow_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-56)

  Source: [functions.h:1658](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1658) · [functions.h:1659](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1659)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6f7712bdf7003dea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_r_pow_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1659)

- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2988)

  Exec RSubScalar

  **Call shape [`exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2988):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_sub_scalar(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_sub_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-56)

  Source: [functions.h:1620](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1620) · [functions.h:1621](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1621)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f4ec30306c760845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_r_sub_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1621)

- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L3006)

  Exec Round

  **Call shape [`exec_round`](../../docs/core_catalog/bindings/ml.lm2#L3006):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_round(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [round.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-80)

  Source: [functions.h:2298](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2298) · [functions.h:2299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2299)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cddc7b815cbc124f).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_round](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2299)

- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L3030)

  Exec Sign

  **Call shape [`exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L3030):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sign(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sign.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-45)

  Source: [functions.h:1683](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1683) · [functions.h:1684](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1684)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6c991cfae0edf4e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_sign](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1684)

- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L3060)

  Exec Sub2

  **Call shape [`exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L3060):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sub2(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sub2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-79)

  Source: [functions.h:1471](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1471) · [functions.h:1472](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1472)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9feffe6a98ea6562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_sub2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1472)

- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3102)

  Free Abs local context

  **Call shape [`free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3102):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_abs_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [abs.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=en#line-77)

  Source: [functions.h:2223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2223) · [functions.h:2224](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2224)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_be7be342afc396bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_abs_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2224)

- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3108)

  Free Add2 local context

  **Call shape [`free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3108):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_add2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add2.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=en#line-75)

  Source: [functions.h:1417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1417) · [functions.h:1418](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1418)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ba21cadd59e5b13f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_add2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1418)

- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3114)

  Free AddScalar local context

  **Call shape [`free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3114):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_add_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [add_scalar.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=en#line-64)

  Source: [functions.h:1558](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1558) · [functions.h:1559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1559)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_87fc70b9849dbe57).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_add_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1559)

- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3216)

  Free Div2 local context

  **Call shape [`free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3216):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_div2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [div2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=en#line-73)

  Source: [functions.h:1519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1519) · [functions.h:1520](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1520)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5623847fdf52f4e7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_div2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1520)

- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3234)

  Free Exp local context

  **Call shape [`free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3234):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_exp_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [exp.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=en#line-76)

  Source: [functions.h:2236](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2236) · [functions.h:2237](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2237)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d7291963c5aba664).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_exp_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2237)

- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3258)

  Free Log local context

  **Call shape [`free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3258):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_log_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=en#line-75)

  Source: [functions.h:2249](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2249) · [functions.h:2250](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2250)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1a15935e408397e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_log_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2250)

- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3282)

  Free Maximum2 local context

  **Call shape [`free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3282):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_maximum2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=en#line-53)

  Source: [functions.h:1706](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1706) · [functions.h:1707](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1707)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cf18be5fa3d7e2b9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_maximum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1707)

- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3288)

  Free MaximumScalar local context

  **Call shape [`free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3288):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [maximum_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=en#line-51)

  Source: [functions.h:1744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1744) · [functions.h:1745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1745)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_be41390369c3d5c2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_maximum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1745)

- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3300)

  Free Minimum2 local context

  **Call shape [`free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3300):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_minimum2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=en#line-53)

  Source: [functions.h:1693](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1693) · [functions.h:1694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1694)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1237832555f3b29c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_minimum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1694)

- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3306)

  Free MinimumScalar local context

  **Call shape [`free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3306):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minimum_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=en#line-51)

  Source: [functions.h:1725](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1725) · [functions.h:1726](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1726)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_839e38b1f7bf17a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_minimum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1726)

- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3312)

  Free Mul2 local context

  **Call shape [`free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3312):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mul2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul2.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=en#line-74)

  Source: [functions.h:1487](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1487) · [functions.h:1488](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1488)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd356a151a973a06).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_mul2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1488)

- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3318)

  Free MulScalar local context

  **Call shape [`free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3318):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mul_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mul_scalar.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=en#line-69)

  Source: [functions.h:1578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1578) · [functions.h:1579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1579)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_880b35d49d99e501).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_mul_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1579)

- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3330)

  Free Pow2 local context

  **Call shape [`free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3330):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pow2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=en#line-53)

  Source: [functions.h:1538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1538) · [functions.h:1539](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1539)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_319ff3bef1fe7167).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_pow2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1539)

- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3336)

  Free PowScalar local context

  **Call shape [`free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3336):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pow_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pow_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=en#line-51)

  Source: [functions.h:1598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1598) · [functions.h:1599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1599)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b216e78234a5273e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1599)

- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3348)

  Free RDivScalar local context

  **Call shape [`free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3348):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_div_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=en#line-51)

  Source: [functions.h:1636](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1636) · [functions.h:1637](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1637)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_50a3385bcb5319c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_r_div_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1637)

- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3354)

  Free RPowScalar local context

  **Call shape [`free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3354):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_pow_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=en#line-51)

  Source: [functions.h:1655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1655) · [functions.h:1656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1656)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a859cc9c441bafff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_r_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1656)

- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3360)

  Free RSubScalar local context

  **Call shape [`free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3360):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r_sub_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=en#line-51)

  Source: [functions.h:1617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1617) · [functions.h:1618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1618)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_08fad4a89d68eb14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_r_sub_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1618)

- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3378)

  Free Round local context

  **Call shape [`free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3378):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_round_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [round.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=en#line-75)

  Source: [functions.h:2295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2295) · [functions.h:2296](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2296)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bc59c96fa6b796dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_round_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2296)

- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3402)

  Free Sign local context

  **Call shape [`free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3402):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sign_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sign.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=en#line-40)

  Source: [functions.h:1680](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1680) · [functions.h:1681](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bda6fc2c0b3374dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_sign_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1681)

- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3432)

  Free Sub2 local context

  **Call shape [`free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3432):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sub2_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sub2.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=en#line-74)

  Source: [functions.h:1468](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1468) · [functions.h:1469](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1469)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e34038c0f71440c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_sub2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1469)

<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2388)

  Allocate BatchMatmul local context

  **Call shape [`allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2388):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_matmul.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-48)

  Source: [batch_matmul.c:47](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/batch_matmul.c#L47) · [functions.h:2279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2279)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2e6de29dee3316fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_batch_matmul_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2280)

- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L2760)

  Exec BatchMatmul

  **Call shape [`exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L2760):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_batch_matmul(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_matmul.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-142)

  Source: [functions.h:2285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2285) · [functions.h:2286](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2286)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1af3c3f7fbccb42f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_batch_matmul](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2286)

- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3132)

  Free BatchMatmul local context

  **Call shape [`free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3132):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_batch_matmul_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_matmul.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=en#line-110)

  Source: [functions.h:2282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2282) · [functions.h:2283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2283)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1bfcfd49b8dc2e26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_batch_matmul_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2283)

<a id="family-nn-normalize"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2394)

  Allocate BatchNormalization local context

  **Call shape [`allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2394):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_normalization.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-38)

  Source: [batch_normalization.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/batch_normalization.c#L36) · [functions.h:924](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L924)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_fa6fb2d6c48d434e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_batch_normalization_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L926)

- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L2766)

  Exec BatchNormalization

  **Call shape [`exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L2766):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_batch_normalization(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_normalization.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-191)

  Source: [functions.h:931](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L931) · [functions.h:932](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1c38ae42c07e6d5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_batch_normalization](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L932)

- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3138)

  Free BatchNormalization local context

  **Call shape [`free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3138):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_batch_normalization_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [batch_normalization.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=en#line-94)

  Source: [functions.h:928](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L928) · [functions.h:929](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d4d217e33bee609b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_batch_normalization_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L929)

<a id="family-nn-context"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2550)

  Allocate MeanSubtraction local context

  **Call shape [`allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2550):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mean_subtraction.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-28)

  Source: [mean_subtraction.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L27) · [functions.h:1157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1157)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_83381025bcfbee43).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_mean_subtraction_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1158)

- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L2922)

  Exec MeanSubtraction

  **Call shape [`exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L2922):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mean_subtraction.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-62)

  Source: [mean_subtraction.c:58](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L58) · [functions.h:1163](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1163)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b63a70e5b2148838).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_mean_subtraction](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1164)

- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3294)

  Free MeanSubtraction local context

  **Call shape [`free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3294):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mean_subtraction.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=en#line-53)

  Source: [functions.h:1160](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1160) · [functions.h:1161](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1161)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_700199c3db683cfc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_mean_subtraction_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1161)

<a id="family-nn-reduce"></a>
### Axis reductions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2694)

  Allocate Sum local context

  **Call shape [`allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2694):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sum_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-37)

  Source: [sum.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/reduction/sum.c#L36) · [functions.h:1216](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1216)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bafb130cca2e6e0b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_sum_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1217)

- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L3066)

  Exec Sum

  **Call shape [`exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L3066):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sum(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-86)

  Source: [functions.h:1222](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1222) · [functions.h:1223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a05a946e247687a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_sum](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1223)

- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3438)

  Free Sum local context

  **Call shape [`free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3438):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sum_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=en#line-76)

  Source: [functions.h:1219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1219) · [functions.h:1220](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7ef1d0dfc98b3224).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_sum_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1220)

<a id="purpose-activation"></a>
## Activations

An activation transforms a neuron or layer output. During training, its derivative participates in gradient propagation.


<a id="family-nn-activation"></a>
### Activation functions

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2412)

  @}

  **Call shape [`allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2412):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_sigmoid.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-36)

  Source: [binary_sigmoid.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_sigmoid.c#L35) · [functions.h:3922](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3922)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_19fb4dcc0e3a0dda).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3934)

- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2418)

  @}

  **Call shape [`allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2418):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_tanh.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-36)

  Source: [binary_tanh.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_tanh.c#L35) · [functions.h:3941](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3941)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c84735183e4303a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3947)

- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2454)

  Allocate CReLU local context

  **Call shape [`allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2454):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_crelu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crelu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-39)

  Source: [crelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L38) · [functions.h:688](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_776cd883c107ccb1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: allocate_crelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L689)

- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2508)

  Allocate LeakyReLU local context

  **Call shape [`allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2508):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [leakyrelu.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-28)

  Source: [leakyrelu.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/leakyrelu.c#L27) · [functions.h:592](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9c57e20451a117c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: allocate_leaky_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L593)

- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2598)

  Allocate PReLU local context

  **Call shape [`allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2598):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_prelu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [prelu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-39)

  Source: [prelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/prelu.c#L38) · [functions.h:727](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L727)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ffb17441094d1876).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: allocate_prelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L728)

- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2622)

  Allocate ReLU local context

  **Call shape [`allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2622):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_relu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relu.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-41)

  Source: [relu.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/relu.c#L40) · [functions.h:572](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_59c8d73901f148d4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: allocate_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L573)

- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2652)

  @}

  **Call shape [`allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2652):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sigmoid.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-38)

  Source: [sigmoid.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/sigmoid.c#L37) · [functions.h:515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c73ba4d6c315c569).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L528)

- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2712)

  @}

  **Call shape [`allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2712):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_tanh_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tanh.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-38)

  Source: [tanh.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/tanh.c#L37) · [functions.h:548](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_43c5d4ac7645850c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L554)

- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2784)

  Exec BinarySigmoid

  **Call shape [`exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2784):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_sigmoid(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_sigmoid.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-76)

  Source: [functions.h:3939](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3939) · [functions.h:3940](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3940)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c87603918a2192b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_sigmoid](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3940)

- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2790)

  Exec BinaryTanh

  **Call shape [`exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2790):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_tanh(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_tanh.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-76)

  Source: [functions.h:3952](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3952) · [functions.h:3953](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3953)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_80ac6c33a35b36e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_tanh](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3953)

- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L2826)

  Exec CReLU

  **Call shape [`exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L2826):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_crelu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crelu.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-94)

  Source: [crelu.c:89](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L89) · [functions.h:694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aeb08e320766394f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: exec_crelu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L695)

- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L2880)

  Exec LeakyReLU

  **Call shape [`exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L2880):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_leaky_relu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [leakyrelu.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-62)

  Source: [functions.h:598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L598) · [functions.h:599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1f267960f1fa1ea8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: exec_leaky_relu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L599)

- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L2970)

  Exec PReLU

  **Call shape [`exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L2970):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_prelu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [prelu.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-86)

  Source: [functions.h:733](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L733) · [functions.h:734](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e270ea391425ce7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: exec_prelu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L734)

- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L2994)

  Exec ReLU

  **Call shape [`exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L2994):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_relu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relu.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-96)

  Source: [functions.h:578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L578) · [functions.h:579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_042a9c4f38cc5ef9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: exec_relu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L579)

- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L3024)

  Exec Sigmoid

  **Call shape [`exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L3024):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sigmoid(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sigmoid.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-83)

  Source: [functions.h:533](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L533) · [functions.h:534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6930e6513f04ad28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_sigmoid](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L534)

- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L3084)

  Exec Tanh

  **Call shape [`exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L3084):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_tanh(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tanh.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-77)

  Source: [functions.h:559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L559) · [functions.h:560](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e39505f7d633c434).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_tanh](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L560)

- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3156)

  Free BinarySigmoid local context

  **Call shape [`free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3156):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_sigmoid.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=en#line-71)

  Source: [functions.h:3936](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3936) · [functions.h:3937](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3937)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1f2865b968cc3bee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3937)

- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3162)

  Free BinaryTanh local context

  **Call shape [`free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3162):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_tanh_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_tanh.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=en#line-71)

  Source: [functions.h:3949](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3949) · [functions.h:3950](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3950)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5ecad27a81a689f9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3950)

- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3198)

  Free CReLU local context

  **Call shape [`free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3198):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_crelu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crelu.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=en#line-80)

  Source: [functions.h:691](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L691) · [functions.h:692](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0aea2e13a9fc07a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: free_crelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L692)

- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3252)

  Free LeakyReLU local context

  **Call shape [`free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3252):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_leaky_relu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [leakyrelu.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=en#line-57)

  Source: [functions.h:595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L595) · [functions.h:596](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5fdf4b1547ba3f2c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: free_leaky_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L596)

- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3342)

  Free PReLU local context

  **Call shape [`free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3342):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_prelu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [prelu.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=en#line-76)

  Source: [functions.h:730](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L730) · [functions.h:731](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_af0b10a3866a2e3e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: free_prelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L731)

- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3366)

  Free ReLU local context

  **Call shape [`free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3366):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_relu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relu.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=en#line-90)

  Source: [functions.h:575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L575) · [functions.h:576](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4bfb250ef919b4d7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnabla_c_runtime: free_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L576)

- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3396)

  Free Sigmoid local context

  **Call shape [`free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3396):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sigmoid_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sigmoid.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=en#line-78)

  Source: [functions.h:530](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L530) · [functions.h:531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d02eb93e3da8ffd8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L531)

- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3456)

  Free Tanh local context

  **Call shape [`free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3456):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_tanh_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tanh.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=en#line-72)

  Source: [functions.h:556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L556) · [functions.h:557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7da2eec1b6672d88).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L557)

<a id="family-nn-context-2"></a>
### Functions and their contexts

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2436)

  Allocate CELU local context

  **Call shape [`allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2436):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_celu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [celu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-39)

  Source: [celu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L38) · [functions.h:708](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_27736f5621e9abb5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_celu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L709)

- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2484)

  Allocate ELU local context

  **Call shape [`allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2484):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_elu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [elu.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-26)

  Source: [functions.h:649](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L649) · [functions.h:650](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6931f941e795126e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_elu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L650)

- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2640)

  Allocate SELU local context

  **Call shape [`allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2640):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_selu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [selu.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-26)

  Source: [functions.h:669](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L669) · [functions.h:670](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cf88b6116eb48b2e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_selu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L670)

- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2706)

  @}

  **Call shape [`allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2706):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_swish_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [swish.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-38)

  Source: [swish.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/swish.c#L37) · [functions.h:535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aaae92efb48a9079).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_swish_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L541)

- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L2808)

  Exec CELU

  **Call shape [`exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L2808):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_celu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [celu.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-93)

  Source: [celu.c:88](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L88) · [functions.h:714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b3f07a8d2e83b1a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_celu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L715)

- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L2856)

  Exec ELU

  **Call shape [`exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L2856):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_elu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [elu.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-45)

  Source: [functions.h:655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L655) · [functions.h:656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_553420b88ae17257).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_elu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L656)

- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L3012)

  Exec SELU

  **Call shape [`exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L3012):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_selu(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [selu.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-45)

  Source: [functions.h:675](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L675) · [functions.h:676](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L676)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6ed9bef827618b00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_selu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L676)

- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L3078)

  Exec Swish

  **Call shape [`exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L3078):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_swish(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [swish.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-82)

  Source: [functions.h:546](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L546) · [functions.h:547](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1604ca3d7fa0b3d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_swish](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L547)

- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3180)

  Free CELU local context

  **Call shape [`free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3180):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_celu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [celu.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=en#line-79)

  Source: [functions.h:711](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L711) · [functions.h:712](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aa7c9fe455e88bd6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_celu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L712)

- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3228)

  Free ELU local context

  **Call shape [`free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3228):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_elu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [elu.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=en#line-40)

  Source: [functions.h:652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L652) · [functions.h:653](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_870ffe1ed0e4599d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_elu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L653)

- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3384)

  Free SELU local context

  **Call shape [`free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3384):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_selu_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [selu.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=en#line-40)

  Source: [functions.h:672](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L672) · [functions.h:673](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L673)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_28ed0a7a4c290114).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_selu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L673)

- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3450)

  Free Swish local context

  **Call shape [`free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3450):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_swish_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [swish.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=en#line-77)

  Source: [functions.h:543](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L543) · [functions.h:544](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6b507c0e0df03c51).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_swish_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L544)

<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2670)

  Allocate Softmax local context

  **Call shape [`allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2670):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_softmax_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-35)

  Source: [functions.h:611](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L611) · [functions.h:612](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd58b140fae6efa8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_softmax_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L612)

- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L3042)

  Exec Softmax

  **Call shape [`exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L3042):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_softmax(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [softmax.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-79)

  Source: [functions.h:617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L617) · [functions.h:618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_37a9350ce8f5a4e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_softmax](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L618)

- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3414)

  Free Softmax local context

  **Call shape [`free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3414):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_softmax_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [softmax.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=en#line-73)

  Source: [functions.h:614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L614) · [functions.h:615](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_86062892295d5564).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_softmax_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L615)

<a id="purpose-convolution"></a>
## Convolution and pooling

Convolution applies a learned kernel; pooling aggregates values within a window. Kernel size, stride and boundary handling determine the output shape.

**Arguments:** `f` — `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2382)

  Allocate AveragePooling local context

  **Call shape [`allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2382):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [average_pooling.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-22)

  Source: [functions.h:416](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L416) · [functions.h:417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94cb100905f18b80).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: allocate_average_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L417)

- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2406)

  Allocate BinaryConnectConvolution local context

  **Call shape [`allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2406):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_convolution.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-29)

  Source: [functions.h:3991](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3991) · [functions.h:3993](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3993)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e2e3bb43d74776db).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_connect_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3993)

- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2430)

  Allocate BinaryWeightConvolution local context

  **Call shape [`allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2430):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_convolution.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-29)

  Source: [functions.h:4038](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4038) · [functions.h:4040](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4040)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_da2acd6ad9615584).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_weight_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4040)

- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2448)

  Allocate Convolution local context

  **Call shape [`allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2448):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/convolution.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-35) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-35)

  Source: [functions.h:204](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L204) · [functions.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c801c84e1c7dd0a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L205)

- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2460)

  Allocate Deconvolution local context

  **Call shape [`allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2460):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [deconvolution.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-52)

  Source: [deconvolution.c:51](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/deconvolution.c#L51) · [functions.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d3a6651e9f76a17c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_deconvolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L304)

- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2466)

  Allocate DepthwiseConvolution local context

  **Call shape [`allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2466):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-27) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-25)

  Source: [functions.h:277](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L277) · [functions.h:279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b6599fcf28bc6a07).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_depthwise_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L279)

- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2532)

  Allocate MaxPooling local context

  **Call shape [`allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2532):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [max_pooling.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-25)

  Source: [functions.h:392](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L392) · [functions.h:393](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6219b501b40f60ee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: allocate_max_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L393)

- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2700)

  Allocate SumPooling local context

  **Call shape [`allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2700):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum_pooling.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-24)

  Source: [functions.h:453](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L453) · [functions.h:454](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_70a43997e00a24a6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: allocate_sum_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L454)

- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2724)

  Allocate Unpooling local context

  **Call shape [`allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2724):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_unpooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unpooling.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-39)

  Source: [functions.h:473](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L473) · [functions.h:474](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1fd3b66a0b72e0d0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: allocate_unpooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L474)

- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2754)

  Exec AveragePooling

  **Call shape [`exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2754):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_average_pooling(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [average_pooling.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-41)

  Source: [functions.h:422](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L422) · [functions.h:423](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1c74c741a4cf3ecb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: exec_average_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L423)

- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2778)

  Exec BinaryConnectConvolution

  **Call shape [`exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2778):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_connect_convolution(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_convolution.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-58)

  Source: [functions.h:3999](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3999) · [functions.h:4000](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4000)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_db6daca4fa240ad8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_connect_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4000)

- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2802)

  Exec BinaryWeightConvolution

  **Call shape [`exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2802):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_weight_convolution(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_convolution.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-58)

  Source: [functions.h:4046](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4046) · [functions.h:4047](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4047)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e9f270b5743180a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_weight_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4047)

- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2820)

  Exec Convolution

  **Call shape [`exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2820):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_convolution(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [convolution_float.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution_float.c&lang=en#line-143)

  Source: [functions.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L210) · [functions.h:211](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_02ccca4aec0d4641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L211)

- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L2832)

  Exec Deconvolution

  **Call shape [`exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L2832):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_deconvolution(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [deconvolution.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-133)

  Source: [functions.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L309) · [functions.h:310](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_22428a19631acee5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_deconvolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L310)

- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2838)

  Exec DepthwiseConvolution

  **Call shape [`exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2838):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-81) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-224)

  Source: [functions.h:284](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L284) · [functions.h:285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f4615defc46f9b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_depthwise_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L285)

- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2904)

  Exec MaxPooling

  **Call shape [`exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2904):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_max_pooling(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [max_pooling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-43)

  Source: [functions.h:398](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L398) · [functions.h:399](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b530a8ad3d9cbf62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: exec_max_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L399)

- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L3072)

  Exec SumPooling

  **Call shape [`exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L3072):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sum_pooling(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum_pooling.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-42)

  Source: [functions.h:459](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L459) · [functions.h:460](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_db7231f3c9d87072).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: exec_sum_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L460)

- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L3096)

  Exec Unpooling

  **Call shape [`exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L3096):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_unpooling(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unpooling.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-190)

  Source: [functions.h:479](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L479) · [functions.h:480](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d9343089e08687dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: exec_unpooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L480)

- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3126)

  Free AveragePooling local context

  **Call shape [`free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3126):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_average_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [average_pooling.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=en#line-34)

  Source: [functions.h:419](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L419) · [functions.h:420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2353530d2f62e9c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: free_average_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L420)

- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3150)

  Free BinaryConnectConvolution local context

  **Call shape [`free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3150):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_convolution.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=en#line-53)

  Source: [functions.h:3995](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3995) · [functions.h:3997](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3997)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f026de18208aed2d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_connect_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3997)

- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3174)

  Free BinaryWeightConvolution local context

  **Call shape [`free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3174):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_convolution.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=en#line-53)

  Source: [functions.h:4042](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4042) · [functions.h:4044](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4b3d2f16b774a84b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_weight_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4044)

- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3192)

  Free Convolution local context

  **Call shape [`free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3192):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/convolution.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-52) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=en#line-99)

  Source: [functions.h:207](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L207) · [functions.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9d2e1539bfc71796).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L208)

- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3204)

  Free Deconvolution local context

  **Call shape [`free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3204):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_deconvolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [deconvolution.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=en#line-119)

  Source: [functions.h:306](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L306) · [functions.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_82f07069f2a35148).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_deconvolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L307)

- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3210)

  Free DepthwiseConvolution local context

  **Call shape [`free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3210):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-71) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=en#line-203)

  Source: [functions.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L281) · [functions.h:282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d8cd9e12b8403932).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_depthwise_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L282)

- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3276)

  Free MaxPooling local context

  **Call shape [`free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3276):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_max_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [max_pooling.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=en#line-36)

  Source: [functions.h:395](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L395) · [functions.h:396](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7a0cb2c764214d2d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: free_max_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L396)

- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3444)

  Free SumPooling local context

  **Call shape [`free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3444):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sum_pooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sum_pooling.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=en#line-35)

  Source: [functions.h:456](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L456) · [functions.h:457](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7742a0cef16ba174).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: free_sum_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L457)

- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3468)

  Free Unpooling local context

  **Call shape [`free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3468):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_unpooling_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unpooling.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=en#line-87)

  Source: [functions.h:476](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L476) · [functions.h:477](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_399f79d4e4e2fe49).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnabla_c_runtime: free_unpooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L477)

<a id="purpose-model"></a>
## Model construction and execution

| Arguments | Meaning and use |
| --- | --- |
| `context`, `network` | Runtime context and NNB network description. |
| `index`, `shape_index` | Input/output index and axis index; `*_size` returns element count, `*_shape` the selected axis size. |
| `f`, `type`, `allocate_local_context` | Function object, function type and local-state allocation callback for registering an operation. |
| `user_malloc`, `user_free` | Runtime variable allocation and release callbacks. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L2130)

  Add callback function to runtime context.

  **Result:** `rt_return_value_t`

  **Call shape [`rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L2130):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_add_callback(input_context input_type input_allocate_local_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-44) · [nnabla_c_runtime/src/runtime/runtime.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-74)

  Source: [runtime.h:159](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L159) · [runtime.h:164](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0cbb6064365e6d3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_add_callback](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L164)

- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2376)

  Allocate Affine local context

  **Call shape [`allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2376):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-27)

  Source: [affine.c:26](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/affine/affine.c#L26) · [functions.h:106](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2c27f6f45e1ca536).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L107)

- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2400)

  Allocate BinaryConnectAffine local context

  **Call shape [`allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2400):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_affine.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-26)

  Source: [binary_connect_affine.c:24](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_connect_affine.c#L24) · [functions.h:3966](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3966)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1ee0eaf67601c714).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_connect_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3968)

- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2424)

  Allocate BinaryWeightAffine local context

  **Call shape [`allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2424):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_affine.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-27)

  Source: [binary_weight_affine.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_weight_affine.c#L25) · [functions.h:4013](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4013)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9b1aee2d1821ef7f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_binary_weight_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4015)

- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2478)

  Allocate Dropout local context

  **Call shape [`allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2478):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_dropout_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dropout.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-34)

  Source: [dropout.c:33](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/stochasticity/dropout.c#L33) · [functions.h:3347](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3347)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aa03fb2f4583d043).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: allocate_dropout_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3348)

- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L2748)

  Exec Affine

  **Call shape [`exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L2748):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_affine(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-119)

  Source: [functions.h:112](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L112) · [functions.h:113](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0a5ae4b46a0a9063).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L113)

- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L2772)

  Exec BinaryConnectAffine

  **Call shape [`exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L2772):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_connect_affine(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_affine.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-101)

  Source: [functions.h:3973](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3973) · [functions.h:3974](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3974)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c7ea6674a7229b3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_connect_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3974)

- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L2796)

  Exec BinaryWeightAffine

  **Call shape [`exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L2796):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_weight_affine(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-103)

  Source: [functions.h:4020](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4020) · [functions.h:4021](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4021)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e7e3a6fbbb715b27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_binary_weight_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4021)

- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L2850)

  Exec Dropout

  **Call shape [`exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L2850):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_dropout(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dropout.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-76)

  Source: [functions.h:3353](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3353) · [functions.h:3354](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3354)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f861907d1a7d3a43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_dropout](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3354)

- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3120)

  Free Affine local context

  **Call shape [`free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3120):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=en#line-114)

  Source: [functions.h:109](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L109) · [functions.h:110](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e08d11b10c30164e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L110)

- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3144)

  Free BinaryConnectAffine local context

  **Call shape [`free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3144):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_connect_affine.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=en#line-95)

  Source: [functions.h:3970](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3970) · [functions.h:3971](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3971)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ab8a604b82a2efcc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_connect_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3971)

- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3168)

  Free BinaryWeightAffine local context

  **Call shape [`free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3168):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [binary_weight_affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=en#line-97)

  Source: [functions.h:4017](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4017) · [functions.h:4018](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4018)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ed052ea6117ec483).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_binary_weight_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4018)

- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3222)

  Free Dropout local context

  **Call shape [`free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3222):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_dropout_local_context(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dropout.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=en#line-71)

  Source: [functions.h:3350](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3350) · [functions.h:3351](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3351)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_68eb6829d1eec359).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: free_dropout_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3351)

- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2340)

  Create runtime context. In this function only allocates runtime context. You must initialize context with `rt_initialize_context`

  **Result:** `rt_return_value_t`

  **Call shape [`rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2340):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_allocate_context(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-30) · [nnabla_c_runtime/src/runtime/runtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-30)

  Source: [runtime.h:151](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L151) · [runtime.h:157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a053ee6d3dfef8cb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_allocate_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L157)

- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2306)

  return c runtime version string

  **Call shape [`rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2306):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_c_runtime_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-237) · [nnabla_c_runtime/src/runtime/runtime.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-399)

  Source: [runtime.h:316](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L316) · [runtime.h:317](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_32da5c15bfc12106).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_c_runtime_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L317)

- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L3508)

  Execute feed forward calculation.

  **Result:** `rt_return_value_t`

  **Call shape [`rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L3508):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_forward(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-226) · [nnabla_c_runtime/src/runtime/runtime.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-373)

  Source: [runtime.h:292](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L292) · [runtime.h:295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6fd75676788467ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_forward](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L295)

- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2347)

  Free context.

  **Result:** `rt_return_value_t`

  **Call shape [`rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2347):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_free_context(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-161) · [nnabla_c_runtime/src/runtime/runtime.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-248)

  Source: [runtime.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L205) · [runtime.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_abc7864c9fbe511f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_free_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L208)

- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L2159)

  Initialize runtime context with parsing `nn_network_t`. Initialize all functions in context and prepare forward calculation.

  **Result:** `rt_return_value_t`

  **Call shape [`rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L2159):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_initialize_context(input_context input_network)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-61) · [nnabla_c_runtime/src/runtime/runtime.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-104)

  Source: [runtime.h:169](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L169) · [runtime.h:202](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_995b1cfa76d1d63b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_initialize_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L202)

- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2210)

  Get input buffer at index NOTE: This function may use for debug purpose.

  **Result:** pointer

  **Call shape [`rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2210):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_buffer(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-215) · [nnabla_c_runtime/src/runtime/runtime.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-318)

  Source: [runtime.h:235](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L235) · [runtime.h:240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2808dfbd7aa994bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_input_buffer](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L240)

- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2173)

  Get dimension of input data at index

  **Result:** Dimension size

  **Call shape [`rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2173):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_dimension(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-211) · [nnabla_c_runtime/src/runtime/runtime.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-307)

  Source: [runtime.h:221](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L221) · [runtime.h:225](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_04972c92424587f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_input_dimension](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L225)

- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2257)

  Shape size at shape_index.

  **Result:** Size

  **Call shape [`rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2257):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_shape(input_context input_index input_shape_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-213) · [nnabla_c_runtime/src/runtime/runtime.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-312)

  Source: [runtime.h:227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L227) · [runtime.h:232](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f458dc82f69b2b94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_input_shape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L232)

- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2181)

  Size of input data at index

  **Result:** Size of data

  **Call shape [`rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2181):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_size(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-209) · [nnabla_c_runtime/src/runtime/runtime.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-293)

  Source: [runtime.h:215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L215) · [runtime.h:219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8687f6f531099ef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_input_size](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L219)

- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2232)

  Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

  **Result:** pointer to variable description.

  **Call shape [`rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2232):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_variable(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-224) · [nnabla_c_runtime/src/runtime/runtime.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-357)

  Source: [runtime.h:274](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L274) · [runtime.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b5bcd6010ee364d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_input_variable](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L281)

- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2312)

  return nnabla version string

  **Call shape [`rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2312):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnabla_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-236) · [nnabla_c_runtime/src/runtime/runtime.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-397)

  Source: [runtime.h:313](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L313) · [runtime.h:314](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_13c3614275336dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_nnabla_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L314)

- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2318)

  return nnb revision

  **Call shape [`rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2318):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnb_revision()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-242) · [nnabla_c_runtime/src/runtime/runtime.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-403)

  Source: [runtime.h:322](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L322) · [runtime.h:323](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bc04d706a56fdb1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_nnb_revision](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L323)

- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L2327)

  return nnb version number

  **LMX example:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnb_version()
  ```

  Source-grounded example from the component help. Expected result: 3. Execution: NOT_RUN.

  **Call shape [`rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L2327):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnb_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-238) · [nnabla_c_runtime/src/runtime/runtime.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-401)

  Source: [runtime.h:319](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L319) · [runtime.h:320](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ba13fbc7a4db6d45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_nnb_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L320)

- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L3490)

  Get number of network inputs.

  **Result:** Number of inputs

  **Call shape [`rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L3490):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_num_of_input(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-207) · [nnabla_c_runtime/src/runtime/runtime.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-289)

  Source: [runtime.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L210) · [runtime.h:213](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94f0e8bd75b127bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_num_of_input](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L213)

- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L3497)

  Get number of network outputs.

  **Result:** Number of outputs

  **Call shape [`rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L3497):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_num_of_output(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-208) · [nnabla_c_runtime/src/runtime/runtime.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-323)

  Source: [runtime.h:242](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L242) · [runtime.h:245](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_26cec71d738841ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_num_of_output](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L245)

- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2218)

  Get output buffer at index NOTE: This function may use for debug purpose.

  **Result:** pointer

  **Call shape [`rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2218):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_buffer(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-216) · [nnabla_c_runtime/src/runtime/runtime.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-352)

  Source: [runtime.h:267](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L267) · [runtime.h:272](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_971e85d3d56dbe3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_output_buffer](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L272)

- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2189)

  Get dimension of output data at index

  **Result:** Dimension size

  **Call shape [`rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2189):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_dimension(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-212) · [nnabla_c_runtime/src/runtime/runtime.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-341)

  Source: [runtime.h:253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L253) · [runtime.h:257](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a987b954dca43e9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_output_dimension](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L257)

- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2266)

  Shape size at shape_index.

  **Result:** Size

  **Call shape [`rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2266):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_shape(input_context input_index input_shape_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-214) · [nnabla_c_runtime/src/runtime/runtime.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-346)

  Source: [runtime.h:259](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L259) · [runtime.h:264](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_833c153b1de6df78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_output_shape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L264)

- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2197)

  Size of output data at index

  **Result:** Size of data

  **Call shape [`rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2197):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_size(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-210) · [nnabla_c_runtime/src/runtime/runtime.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-327)

  Source: [runtime.h:247](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L247) · [runtime.h:251](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_28f5bf46de8a0dfb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_output_size](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L251)

- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2241)

  Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

  **Result:** pointer to variable description.

  **Call shape [`rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2241):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_variable(input_context input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-225) · [nnabla_c_runtime/src/runtime/runtime.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-365)

  Source: [runtime.h:283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L283) · [runtime.h:290](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ca20214b674c778e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_output_variable](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L290)

- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L2042)

  user set free func.

  **Call shape [`rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L2042):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_free(input_user_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-42) · [nnabla_c_runtime/src/runtime/runtime.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-66)

  Source: [runtime.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L309) · [runtime.h:311](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8553347ed4ad0f7f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_set_free](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L311)

- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2062)

  user set malloc func.

  **Call shape [`rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2062):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_malloc(input_user_malloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-41) · [nnabla_c_runtime/src/runtime/runtime.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-58)

  Source: [runtime.h:305](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L305) · [runtime.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c43222506a7d1d2f).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_set_malloc](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L307)

- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L2082)

  user set variable free func.

  **Call shape [`rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L2082):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_variable_free(input_user_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-40) · [nnabla_c_runtime/src/runtime/runtime.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-50)

  Source: [runtime.h:301](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L301) · [runtime.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d6bb4ddce729a7a3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_set_variable_free](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L303)

- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2102)

  user set variable malloc func.

  **Call shape [`rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L2102):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_variable_malloc(input_user_malloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [compat/src/runtime/runtime.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-39) · [nnabla_c_runtime/src/runtime/runtime.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=en#line-42)

  Source: [runtime.h:297](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L297) · [runtime.h:299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd8fe2de86e79c30).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: rt_set_variable_malloc](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L299)

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Example: `ml\nnabla\rt_nnb_version`

Read the binary-format version expected by the pinned runtime before admitting a serialized network.

```lm2
Examples:
    usage:
        return: const_int
        run:
            return: ml\nnabla\rt_nnb_version()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Conditions of this example:

- This fixed expected value applies to the retained runtime snapshot, whose NN_BINARY_FORMAT_VERSION is 3; it is not a claim about future releases.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` describe tensors (`shape`, `type`, `data`), and `local_context` stores operation parameters. `allocate_*` prepares workspace, `exec_*` computes outputs, `free_*` releases workspace. |
| `data`, `size` | Serialized-network buffer and its byte size for NNB reading/validation. |

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L2868)

  Exec Flip

  **Call shape [`exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L2868):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_flip(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [flip.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=en#line-83)

  Source: [functions.h:2720](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2720) · [functions.h:2721](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2721)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aef941bbf596908e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_flip](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2721)

- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L2874)

  Exec Identity

  **Call shape [`exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L2874):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_identity(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identity.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=en#line-75)

  Source: [functions.h:2265](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2265) · [functions.h:2266](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2266)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3028934063a2c1c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_identity](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2266)

- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L2892)

  Exec MatrixDiag

  **Call shape [`exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L2892):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_matrix_diag(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=en#line-82)

  Source: [functions.h:2822](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2822) · [functions.h:2823](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2823)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5e1738fc705217f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_matrix_diag](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2823)

- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L2898)

  Exec MatrixDiagPart

  **Call shape [`exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L2898):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_matrix_diag_part(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix_diag_part.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=en#line-82)

  Source: [functions.h:2835](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2835) · [functions.h:2836](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2836)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_426f22462c2d059c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_matrix_diag_part](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2836)

- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L2952)

  Exec Pad

  **Call shape [`exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L2952):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pad(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pad.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=en#line-108)

  Source: [functions.h:2606](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2606) · [functions.h:2607](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2607)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4d1bf3072e26bec3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_pad](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2607)

- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L3018)

  Exec Shift

  **Call shape [`exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L3018):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_shift(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=en#line-118)

  Source: [functions.h:2747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2747) · [functions.h:2748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2748)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_04792bd241baacfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime: exec_shift](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2748)

- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2114)

  **Call shape [`lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2114):**

  ```lm2
  ml\nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnb_checked.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=en#line-65)

  Source: [lmx_nnabla_nnb.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bf6ef0a2670a7b10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)

[All operator groups](../operators.en.md)
