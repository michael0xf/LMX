# Machine learning

Machine learning — the Genann, KANN, Neural Network (afan0918), NNoM and Tinn libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml`.

Working with a model involves preparing data and network structure, running a forward calculation, and, for training, computing loss and updating parameters. Tensor shapes, value types and intermediate storage follow the particular model.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Genann | [Help](../../docs/core_catalog/bindings/genann_genann.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L267) | genann implements small fully connected neural networks with selectable activation callbacks. |
| KANN | [Help](../../docs/core_catalog/bindings/kann_kann.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L469) | Build computational graphs for neural networks and automatic differentiation with explicit node dimensions. |
| Neural Network (afan0918) | [Help](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L10) | Build and train dense neural networks; the scalar error helper computes half the squared output difference. |
| Tinn | [Help](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L7679) | Train a one-hidden-layer neural network whose Tinn struct contains pointers to mutable weights and activation buffers. |
| NNoM | [Help](../../docs/core_catalog/bindings/nnom_nnom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L3985) | Small neural-network inference for embedded systems. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Linear activation through a named signature

This template receives `ann`, a pointer to a live native `genann`, and the value `a`. The named signature describes its exact inputs and result; the call returns a native `double`. For `a = 3.25`, linear activation returns `3.25`.

```lm2
GenannLinearExample:
    @ml\genann\const_genann: ann
    double: a
    return: double
    run:
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear ml\genann\genann_act_linear
        return: linear(ann := ann, a := a)
```

Load `bindings/ml.lm2`, `signatures/components/genann_genann.lmx` and the selected Genann native declarations. The local `ml\genann\const_genann` descriptor retains C `const genann`; `@` supplies the pointer level required by `ann`. The external caller supplies `ann` and `a` to this example DATA; the example forwards them to the adapter's separate DATA. Execution status: `NOT_RUN`.

[Example source](../../docs/core_catalog/signatures/examples/usage.lm2#L24).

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

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4555)

  (deprecated) change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4555):**

  ```lm2
  ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-228)

  Source: [nnom_tensor.c:225](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L225) · [nnom_tensor.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_53abb74e81bf1a55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L442)

  Returns a new copy of ann.

  **Call shape [`genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L442):**

  ```lm2
  ml\genann\genann_copy(input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-181)

  Source: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2abeb2ab6b304ac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_copy](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L312)

  Creates and returns a new ann.

  **Call shape [`genann_init`](../../docs/core_catalog/bindings/ml.lm2#L312):**

  ```lm2
  ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-104)

  Source: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_43af6dcbdac5233e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_init](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4563)

  deprecated.

  **Call shape [`hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4563):**

  ```lm2
  ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-210)

  Source: [nnom_tensor.c:207](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L207) · [nnom_tensor.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2509e8fcef52db6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1389)

  **Call shape [`kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1389):**

  ```lm2
  ml\kann\kann_clone(input_a input_batch_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-94)

  Source: [kann.h:95](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8fb2804d47c5dcac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1429)

  Copy internal values back to a node

  **Call shape [`kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1429):**

  ```lm2
  ml\kann\kann_copy_mt(input_a input_mbs input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-409)

  Source: [kann.h:139](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L139) · [kann.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_82c432d9de452161).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_copy_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1530)

  Bind float arrays to feed nodes

  **Result:** number of matching feed nodes

  **Call shape [`kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1530):**

  ```lm2
  ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-162)

  Source: [kann.h:112](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L112) · [kann.h:122](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_643c4425eaf59884).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_feed_bind](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

- [`ml\kann_new`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61)

  Generate a network from a computational graph

  **Result:** network on success, or NULL otherwise

  **Call form `kann_new`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-59)

  Source: [kann.h:69](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L69) · [kann.h:82](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L565)

  **Call shape [`kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L565):**

  ```lm2
  ml\kann\kann_new_bias(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-671)

  Source: [kann.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7c10c6d99eb153dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_bias](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d)

  flag can be KAD_CONST or KAD_VAR

  **Call form `kann_new_leaf`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-660)

  Source: [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_leaf](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336)

  **Call form `kann_new_leaf2`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-560)

  Source: [kann.h:225](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_leaf2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1542)

  **Call shape [`kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1542):**

  ```lm2
  ml\kann\kann_new_scalar(input_flag input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-668)

  Source: [kann.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d3c75130d9276bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_scalar](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L556)

  **Call shape [`kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L556):**

  ```lm2
  ml\kann\kann_new_weight(input_n_row input_n_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-669)

  Source: [kann.h:220](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_14cc94c50803edbc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4591)

  initialise/create new tensor

  **Call shape [`new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4591):**

  ```lm2
  ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-53)

  Source: [nnom_tensor.c:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L52) · [nnom_tensor.h:25](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a64702b7b31e4b9e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7299)

  memory (malloc + memeset 0)

  **Call shape [`nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7299):**

  ```lm2
  ml\nnom\nnom_mem(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-58)

  Source: [nnom.h:384](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L384) · [nnom.h:385](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3074294852097c20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_mem](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)

- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6466)

  get how much memory has been taken

  **Call shape [`nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6466):**

  ```lm2
  ml\nnom\nnom_mem_stat()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-70)

  Source: [nnom.h:387](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L387) · [nnom.h:388](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_efba9a4bb5a511cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_mem_stat](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)

- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7211)

  change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7211):**

  ```lm2
  ml\nnom\tensor_chw2hwc_q7(input_des input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-183)

  Source: [nnom_tensor.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L181) · [nnom_tensor.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab0516d24f265c71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7200)

  this method copy the attributes of a tensor to a new tensor before that, src and des tensor must already have QTYPE and NUM_OF_DIM set. Note, the tensors must have the same lenght. this method wont cpy the memory pointer data (we will assign memory later after building)

  **Call shape [`tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7200):**

  ```lm2
  ml\nnom\tensor_cpy_attr(input_des input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-137)

  Source: [nnom_tensor.c:134](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L134) · [nnom_tensor.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b0639746a6f726cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7227)

  **Call shape [`tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7227):**

  ```lm2
  ml\nnom\tensor_get_num_channel(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-39)

  Source: [nnom_tensor.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fb33e38e53a95107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7218)

  only support 3d tensor change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7218):**

  ```lm2
  ml\nnom\tensor_hwc2chw_q7(input_des input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-162)

  Source: [nnom_tensor.c:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L160) · [nnom_tensor.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3c3cc09a99052b75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5761)

  set tensor by pointer for tensor with quantized type NNOM_QTYPE_PER_AXIS

  **Call shape [`tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5761):**

  ```lm2
  ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-111)

  Source: [nnom_tensor.c:109](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L109) · [nnom_tensor.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4038f098f9a3f9d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5740)

  set tensor by value for tensor with quantized type NNOM_QTYPE_PER_TENSOR

  **Call shape [`tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5740):**

  ```lm2
  ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-93)

  Source: [nnom_tensor.c:91](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L91) · [nnom_tensor.h:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_de13283095be87dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7233)

  tensor size

  **Call shape [`tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7233):**

  ```lm2
  ml\nnom\tensor_size(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-22)

  Source: [nnom_tensor.c:21](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L21) · [nnom_tensor.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5cf3220627d37216).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7238)

  **Call shape [`tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7238):**

  ```lm2
  ml\nnom\tensor_size_byte(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-33)

  Source: [nnom_tensor.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_79ed823b5f4e47dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Tensor, network, data set or RNN cell whose resources are released. |
| `p`, `size` | Block to free or new allocation size in bytes. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7246)

  **Call shape [`delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7246):**

  ```lm2
  ml\nnom\delete_tensor(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_tensor.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-85)

  Source: [nnom_tensor.h:24](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f90f53dae7d87561).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L425)

  Frees the memory used by an ann.

  **Call shape [`genann_free`](../../docs/core_catalog/bindings/ml.lm2#L425):**

  ```lm2
  ml\genann\genann_free(input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-207)

  Source: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_beec36282fb8680b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_free](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1786)

  **Call shape [`kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1786):**

  ```lm2
  ml\kann\kann_data_free(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann_data.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-100)

  Source: [kann_data.h:16](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_95ad82ede1496f22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_data_free](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1805)

  delete a network generated by kann_new() or kann_layer_final()

  **Call shape [`kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1805):**

  ```lm2
  ml\kann\kann_delete(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-135)

  Source: [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7b2e99f701e84da9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1811)

  delete a network generated by kann_unroll()

  **Call shape [`kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1811):**

  ```lm2
  ml\kann\kann_delete_unrolled(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-128)

  Source: [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_60df097b606fae6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_delete_unrolled](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6495)

  **Call shape [`nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6495):**

  ```lm2
  ml\nnom\nnom_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-55)

  Source: [nnom.h:337](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0f1704c0b0e1a48c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7293)

  **Call shape [`nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7293):**

  ```lm2
  ml\nnom\nnom_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-36)

  Source: [nnom.h:336](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cf61a397c316f11c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_malloc](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7179)

  **Call shape [`simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7179):**

  ```lm2
  ml\nnom\simple_cell_free(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_simple_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-57)

  Source: [nnom_simple_cell.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b71ac992b3b2e8f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7696)

  **Call shape [`xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7696):**

  ```lm2
  ml\tinn\xtfree(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-161)

  Source: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_d55539903135f7aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtfree](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

<a id="family-data"></a>
### Data and serialization

| Arguments | Meaning and use |
| --- | --- |
| `ann` | Network to save; loading returns a newly created network. |
| `fn`, `path`, `fp`, `in`, `out` | Filename or open stream for reading/writing a model or data. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L406)

  Creates ANN from file saved with genann_write.

  **Call shape [`genann_read`](../../docs/core_catalog/bindings/ml.lm2#L406):**

  ```lm2
  ml\genann\genann_read(input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-151)

  Source: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_1065de2c0e707572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_read](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L395)

  Saves the ann.

  **Call shape [`genann_write`](../../docs/core_catalog/bindings/ml.lm2#L395):**

  ```lm2
  ml\genann\genann_write(input_ann input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-408)

  Source: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_00abdf2bd40c96b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_write](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L477)

  **Call shape [`kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L477):**

  ```lm2
  ml\kann\kann_data_read(input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann_data.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-15)

  Source: [kann_data.h:15](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_415712e1bf7c85a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_data_read](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L486)

  **Call shape [`kann_load`](../../docs/core_catalog/bindings/ml.lm2#L486):**

  ```lm2
  ml\kann\kann_load(input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-520)

  Source: [kann.h:243](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5d66343a2574c3a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1594)

  **Call shape [`kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1594):**

  ```lm2
  ml\kann\kann_load_fp(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-496)

  Source: [kann.h:242](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_faf96c02ae22a93f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_load_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L626)

  **Call shape [`kann_save`](../../docs/core_catalog/bindings/ml.lm2#L626):**

  ```lm2
  ml\kann\kann_save(input_fn input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-488)

  Source: [kann.h:241](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a1e473139a105e9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L935)

  model I/O

  **Call shape [`kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L935):**

  ```lm2
  ml\kann\kann_save_fp(input_fp input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-479)

  Source: [kann.c:473](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L473) · [kann.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e91d8b60c0874fc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_save_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)

- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L7706)

  **Call shape [`xtload`](../../docs/core_catalog/bindings/ml.lm2#L7706):**

  ```lm2
  ml\tinn\xtload(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-143)

  Source: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_eca9a9b4dece9642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtload](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7731)

  **Call shape [`xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7731):**

  ```lm2
  ml\tinn\xtsave(input_arg1 input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-131)

  Source: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_9fbc28e9544b86e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtsave](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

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

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L4368)

  concate method concate requires more than one input module. aux input will be allocated in model.merge()

  **Call shape [`Concat`](../../docs/core_catalog/bindings/ml.lm2#L4368):**

  ```lm2
  ml\nnom\Concat(input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_concat.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-32)

  Source: [nnom_concat.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_concat.c#L30) · [nnom_concat.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cd38bc96115c1273).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6283)

  Cropping layer

  **Call shape [`Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6283):**

  ```lm2
  ml\nnom\Cropping(input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_cropping.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-31)

  Source: [nnom_cropping.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_cropping.c#L30) · [nnom_cropping.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_774afaf17e7441c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6432)

  **Call shape [`Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6432):**

  ```lm2
  ml\nnom\Flatten()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_flatten.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-30)

  Source: [nnom_flatten.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_51337c7719d132d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6289)

  Zero padding layer

  **Call shape [`ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6289):**

  ```lm2
  ml\nnom\ZeroPadding(input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_zero_padding.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-31)

  Source: [nnom_zero_padding.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_zero_padding.c#L30) · [nnom_zero_padding.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_40274caf359f8e2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6835)

  method

  **Call shape [`concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6835):**

  ```lm2
  ml\nnom\concat_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_concat.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-66)

  Source: [nnom_concat.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L42) · [nnom_concat.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4e8eafbeb45ef2ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6840)

  **Call shape [`concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6840):**

  ```lm2
  ml\nnom\concat_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_concat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-149)

  Source: [nnom_concat.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3577cf86ce9b28dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6506)

  API

  **Call shape [`concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6506):**

  ```lm2
  ml\nnom\concat_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_concat.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-22)

  Source: [nnom_concat.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L46) · [nnom_concat.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ad8643fc0145c62b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6873)

  method

  **Call shape [`cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6873):**

  ```lm2
  ml\nnom\cropping_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_cropping.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-45)

  Source: [nnom_cropping.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L36) · [nnom_cropping.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_15131f2ec5ae3064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6878)

  **Call shape [`cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6878):**

  ```lm2
  ml\nnom\cropping_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_cropping.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-69)

  Source: [nnom_cropping.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b65e910468dec551).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6540)

  API

  **Call shape [`cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6540):**

  ```lm2
  ml\nnom\cropping_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_cropping.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-22)

  Source: [nnom_cropping.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L40) · [nnom_cropping.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab820ce61400cb08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6923)

  method

  **Call shape [`flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6923):**

  ```lm2
  ml\nnom\flatten_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_flatten.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-63)

  Source: [nnom_flatten.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L34) · [nnom_flatten.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ec8152a0fb950fe3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6928)

  **Call shape [`flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6928):**

  ```lm2
  ml\nnom\flatten_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_flatten.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-77)

  Source: [nnom_flatten.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_18270a31582363bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6562)

  API

  **Call shape [`flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6562):**

  ```lm2
  ml\nnom\flatten_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_flatten.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-22)

  Source: [nnom_flatten.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L38) · [nnom_flatten.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8fd626948dd258df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4833)

  **Call shape [`local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4833):**

  ```lm2
  ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-985)

  Source: [nnom_local.h:800](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800) · [nnom_local.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5567691e640b7c7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800)

- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5330)

  **Call shape [`local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5330):**

  ```lm2
  ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-985)

  Source: [nnom_local.h:341](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341) · [nnom_local.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_662a5b23e56c19ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341)

- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4848)

  **Call shape [`local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4848):**

  ```lm2
  ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-952)

  Source: [nnom_local.h:788](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788) · [nnom_local.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_766c3d1b6c398061).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788)

- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5345)

  **Call shape [`local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5345):**

  ```lm2
  ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-952)

  Source: [nnom_local.h:329](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329) · [nnom_local.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a69114c43f0fb0a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329)

- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4863)

  **Call shape [`local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4863):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-909)

  Source: [nnom_local.h:776](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776) · [nnom_local.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e5f9854b4ca84c6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776)

- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5360)

  **Call shape [`local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5360):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-908)

  Source: [nnom_local.h:317](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317) · [nnom_local.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4c50973bce36f336).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317)

- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4878)

  **Call shape [`local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4878):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-869)

  Source: [nnom_local.h:764](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764) · [nnom_local.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L764)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_443afb356b10bdfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764)

- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5375)

  **Call shape [`local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5375):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-868)

  Source: [nnom_local.h:305](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305) · [nnom_local.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_630f6b16dab37e85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305)

- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6972)

  **Call shape [`reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6972):**

  ```lm2
  ml\nnom\reshape_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_reshape.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-59)

  Source: [nnom_reshape.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_520f62a5e1aca955).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_free`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a)

  **Call form `reshape_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_reshape.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6978)

  method

  **Call shape [`reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6978):**

  ```lm2
  ml\nnom\reshape_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_reshape.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-73)

  Source: [nnom_reshape.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L44) · [nnom_reshape.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ee4259afcffc6d5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6688)

  API

  **Call shape [`reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6688):**

  ```lm2
  ml\nnom\reshape_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_reshape.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-23)

  Source: [nnom_reshape.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L49) · [nnom_reshape.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_be97084b8b6e6f7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7039)

  method

  **Call shape [`zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7039):**

  ```lm2
  ml\nnom\zero_padding_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_zero_padding.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-64)

  Source: [nnom_zero_padding.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L46) · [nnom_zero_padding.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d461d5fe332ab85e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7044)

  **Call shape [`zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7044):**

  ```lm2
  ml\nnom\zero_padding_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_zero_padding.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-87)

  Source: [nnom_zero_padding.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_aef3c1c3d0d1164b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6732)

  API

  **Call shape [`zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6732):**

  ```lm2
  ml\nnom\zeropadding_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_zero_padding.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-22)

  Source: [nnom_zero_padding.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L42) · [nnom_zero_padding.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7f33310a0587c26f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-nn-pointwise-2"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `Im_in`, `Im_out` | Input/output image arrays; CHW/HWC in the name specifies axis order. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Input width, height and channels; output width/height. Each buffer holds the product of its dimensions. |
| `dim_kernel_x`, `dim_kernel_y` | Replication factors along width and height for upsampling. |
| `bufferA` | Low-level operation work storage, sized for the selected q7/q15 form and image shape. |

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4737)

  **Call shape [`local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4737):**

  ```lm2
  ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-386)

  Source: [nnom_local.h:632](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632) · [nnom_local.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5175b80c9264e0ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632)

- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4751)

  **Call shape [`local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4751):**

  ```lm2
  ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-354)

  Source: [nnom_local.h:621](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621) · [nnom_local.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cf06dbd33f931166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621)

- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5286)

  **Call shape [`local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5286):**

  ```lm2
  ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-387)

  Source: [nnom_local.h:172](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172) · [nnom_local.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b8aac59256ded00d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172)

- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5301)

  customised up sample pooling

  **Call shape [`local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5301):**

  ```lm2
  ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-355)

  Source: [nnom_local.h:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L160) · [nnom_local.h:161](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_681bd15372495969).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)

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

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L4308)

  **Call shape [`Add`](../../docs/core_catalog/bindings/ml.lm2#L4308):**

  ```lm2
  ml\nnom\Add(input_oshift)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-54)

  Source: [nnom_matrix.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bd3ce125abd069a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L4313)

  **Call shape [`Mult`](../../docs/core_catalog/bindings/ml.lm2#L4313):**

  ```lm2
  ml\nnom\Mult(input_oshift)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-78)

  Source: [nnom_matrix.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_74ff5ca3067b0c2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L4318)

  **Call shape [`Sub`](../../docs/core_catalog/bindings/ml.lm2#L4318):**

  ```lm2
  ml\nnom\Sub(input_oshift)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-66)

  Source: [nnom_matrix.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_462830a70a9a29d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L6819)

  **Call shape [`add_run`](../../docs/core_catalog/bindings/ml.lm2#L6819):**

  ```lm2
  ml\nnom\add_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-145)

  Source: [nnom_matrix.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cd9e5d4fa18598d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L6644)

  API

  **Call shape [`add_s`](../../docs/core_catalog/bindings/ml.lm2#L6644):**

  ```lm2
  ml\nnom\add_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-30)

  Source: [nnom_matrix.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L51) · [nnom_matrix.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_198fe1634901afc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6796)

  this function is to add a new IO to current inited IO input, the targeted IO that the new IO will be added to output , the new IO

  **Call shape [`io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6796):**

  ```lm2
  ml\nnom\io_add_aux(input_targeted_io)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-70)

  Source: [nnom_layers.c:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L67) · [nnom_layers.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bb2833491776c71f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1614)

  **Call shape [`kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1614):**

  ```lm2
  ml\kann\kann_layer_layernorm(input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-684)

  Source: [kann.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_51ca3601f1e5b66a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_layernorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1045)

  **Call shape [`kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1045):**

  ```lm2
  ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-586)

  Source: [kann.h:228](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a2070c4394c638ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_layernorm2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5883)

  y = 1 - x

  **Call shape [`local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5883):**

  ```lm2
  ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1582)

  Source: [nnom_local_q15.c:1581](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1581) · [nnom_local.h:886](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L886)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e6e93ebbba0b6e9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_1_minor_z_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L887)

- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5847)

  add

  **Call shape [`local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5847):**

  ```lm2
  ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1496)

  Source: [nnom_local.h:873](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L873) · [nnom_local.h:874](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_35ce1457cd6db1f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)

- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6022)

  add

  **Call shape [`local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6022):**

  ```lm2
  ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1552)

  Source: [nnom_local.h:424](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L424) · [nnom_local.h:425](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_25f0f68781d0f970).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)

- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L5047)

  **Call shape [`local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L5047):**

  ```lm2
  ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1016)

  Source: [nnom_local.h:813](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813) · [nnom_local.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_133c764da66c1ea2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813)

- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5057)

  **Call shape [`local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5057):**

  ```lm2
  ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1034)

  Source: [nnom_local.h:820](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d189fe571d39b18f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5541)

  **Call shape [`local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5541):**

  ```lm2
  ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1120)

  Source: [nnom_local.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381) · [nnom_local.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e465bd1f2dd310f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381)

- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5553)

  matrix dot, it takes reorderd weight as input, (see dense layer for detail. this is basiclly a dense opt without bias)

  **Call shape [`local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5553):**

  ```lm2
  ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1016)

  Source: [nnom_local.h:372](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L372) · [nnom_local.h:374](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0066e4d819140266).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)

- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5857)

  matrix ops q15

  **Call shape [`local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5857):**

  ```lm2
  ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1481)

  Source: [nnom_local_q15.c:1480](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1480) · [nnom_local.h:871](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab994b9a68ea22f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)

- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6032)

  matrix ops

  **Call shape [`local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6032):**

  ```lm2
  ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1537)

  Source: [nnom_local.c:1536](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1536) · [nnom_local.h:421](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_12671a65615b7f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L422)

- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5779)

  matrix operation Q15

  **Call shape [`local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5779):**

  ```lm2
  ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1527)

  Source: [nnom_local.h:852](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L852) · [nnom_local.h:853](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c3de18ac2dffebc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)

- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5954)

  take multiple blocks (>2) as input

  **Call shape [`local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5954):**

  ```lm2
  ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1584)

  Source: [nnom_local.h:430](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L430) · [nnom_local.h:431](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e400495a2f4b932d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)

- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5788)

  **Call shape [`local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5788):**

  ```lm2
  ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1545)

  Source: [nnom_local.h:859](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7b41d6f7cb8a8d1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5963)

  **Call shape [`local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5963):**

  ```lm2
  ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1602)

  Source: [nnom_local.h:437](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_26ca8bca21f5b1b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5797)

  **Call shape [`local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5797):**

  ```lm2
  ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1563)

  Source: [nnom_local.h:865](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a95edd4ff8d33653).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5972)

  **Call shape [`local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5972):**

  ```lm2
  ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1620)

  Source: [nnom_local.h:443](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5a6a737658dea3b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5867)

  sub

  **Call shape [`local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5867):**

  ```lm2
  ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1511)

  Source: [nnom_local.h:876](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L876) · [nnom_local.h:877](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_194e08b040fb2252).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)

- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6042)

  sub

  **Call shape [`local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6042):**

  ```lm2
  ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1567)

  Source: [nnom_local.h:427](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L427) · [nnom_local.h:428](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8674fc489d694411).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)

- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6962)

  **Call shape [`mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6962):**

  ```lm2
  ml\nnom\mult_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-209)

  Source: [nnom_matrix.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a827a95ea21df106).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6649)

  **Call shape [`mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6649):**

  ```lm2
  ml\nnom\mult_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-46)

  Source: [nnom_matrix.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ed91d9abe44bc978).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124)

  this function is to print sumarry

  **Call shape [`prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124):**

  ```lm2
  ml\nnom\prediction_summary(input_pre)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-227)

  Source: [nnom_utils.c:226](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L226) · [nnom_utils.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_046bd9d5bc5d9112).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7009)

  **Call shape [`sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7009):**

  ```lm2
  ml\nnom\sub_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-177)

  Source: [nnom_matrix.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_554a1cd4c69ddf83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6654)

  **Call shape [`sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6654):**

  ```lm2
  ml\nnom\sub_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_matrix.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-38)

  Source: [nnom_matrix.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a134d4333d7a7cac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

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

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L6754)

  Activation

  **Call shape [`Activation`](../../docs/core_catalog/bindings/ml.lm2#L6754):**

  ```lm2
  ml\nnom\Activation(input_act)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-30)

  Source: [nnom_layers.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L90) · [nnom_activation.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_57e713cb0d2363b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: Activation](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)

- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4267)

  **Call shape [`AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4267):**

  ```lm2
  ml\nnom\AdvReLU(input_alpha input_max input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-87)

  Source: [nnom_activation.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_96aa3375eee406f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: AdvReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4285)

  **Call shape [`LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4285):**

  ```lm2
  ml\nnom\LeakyReLU(input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-76)

  Source: [nnom_activation.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f0c6fb462b668c3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: LeakyReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6452)

  **Call shape [`ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6452):**

  ```lm2
  ml\nnom\ReLU()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_activation.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-65)

  Source: [nnom_activation.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_81822521dc0bb300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: ReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4352)

  **Call shape [`Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4352):**

  ```lm2
  ml\nnom\Sigmoid(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-98)

  Source: [nnom_activation.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_631bb4434c300d55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: Sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L4357)

  **Call shape [`TanH`](../../docs/core_catalog/bindings/ml.lm2#L4357):**

  ```lm2
  ml\nnom\TanH(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-109)

  Source: [nnom_activation.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_af9166d408ecf37e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: TanH](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4298)

  **Call shape [`act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4298):**

  ```lm2
  ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-301)

  Source: [nnom_activation.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ffc3592989af783c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_adv_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4576)

  utils

  **Call shape [`act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4576):**

  ```lm2
  ml\nnom\act_get_dec_bit(input_type input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-364)

  Source: [nnom_activation.c:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L363) · [nnom_activation.h:89](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3a6ee1d1e020d8f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_get_dec_bit](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L90)

- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4328)

  **Call shape [`act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4328):**

  ```lm2
  ml\nnom\act_hard_sigmoid(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-351)

  Source: [nnom_activation.h:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5779c65283fd1d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_hard_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4333)

  **Call shape [`act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4333):**

  ```lm2
  ml\nnom\act_hard_tanh(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-339)

  Source: [nnom_activation.h:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e78f1ca0ec9f4899).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_hard_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4276)

  **Call shape [`act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4276):**

  ```lm2
  ml\nnom\act_leaky_relu(input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-289)

  Source: [nnom_activation.h:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_070df2774fa92636).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_leaky_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6419)

  Activation APIs Softmax is not considered as activation in NNoM, Softmax is in layer API.

  **Call shape [`act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6419):**

  ```lm2
  ml\nnom\act_relu()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_activation.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-278)

  Source: [nnom_layers.h:180](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L180) · [nnom_activation.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_50ec4b260ac8d5fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)

- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4338)

  **Call shape [`act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4338):**

  ```lm2
  ml\nnom\act_sigmoid(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-327)

  Source: [nnom_activation.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a2a55bc5bae98281).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4343)

  **Call shape [`act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4343):**

  ```lm2
  ml\nnom\act_tanh(input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-315)

  Source: [nnom_activation.h:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_43e77e2491ef2a2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5625)

  a direct api on tensor

  **Call shape [`act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5625):**

  ```lm2
  ml\nnom\act_tensor_run(input_act input_tensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-383)

  Source: [nnom_activation.c:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L382) · [nnom_activation.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_13f3e328c1d7bf1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_tensor_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L69)

- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72)

  **Call shape [`activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72):**

  ```lm2
  ml\afan_neural_network\activation_function(input_x input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-65)

  Source: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_4740df7b22b29d1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78)

  **Call shape [`activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78):**

  ```lm2
  ml\afan_neural_network\activation_function_derivative(input_x input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-82)

  Source: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_2e329ad92dbc0d2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6814)

  method

  **Call shape [`activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6814):**

  ```lm2
  ml\nnom\activation_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-132)

  Source: [nnom_activation.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L61) · [nnom_activation.h:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_914f42324f2871c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: activation_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)

- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L324)

  **Call shape [`genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L324):**

  ```lm2
  ml\genann\genann_act_linear(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-88)

  Source: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_44616543c9845426).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_linear](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L330)

  **Call shape [`genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L330):**

  ```lm2
  ml\genann\genann_act_relu(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-100)

  Source: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2d8e8e01ac4b3902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: genann: genann_act_relu](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L336)

  **Call shape [`genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L336):**

  ```lm2
  ml\genann\genann_act_sigmoid(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-58)

  Source: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_4d937a0997541b3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_sigmoid](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L342)

  **Call shape [`genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L342):**

  ```lm2
  ml\genann\genann_act_sigmoid_cached(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-74)

  Source: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_bb1da0ca84abfe93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_sigmoid_cached](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L348)

  **Call shape [`genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L348):**

  ```lm2
  ml\genann\genann_act_tanh(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-96)

  Source: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_6160f40b0554ee01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_tanh](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L354)

  **Call shape [`genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L354):**

  ```lm2
  ml\genann\genann_act_threshold(input_ann input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-92)

  Source: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_e22b8ec1b9ecb5b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_threshold](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L415)

  **Call shape [`genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L415):**

  ```lm2
  ml\genann\genann_init_sigmoid_lookup(input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-64)

  Source: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_8a2901250e3e59f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_init_sigmoid_lookup](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5815)

  alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

  **Call shape [`local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5815):**

  ```lm2
  ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1424)

  Source: [nnom_local_q15.c:1422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1422) · [nnom_local.h:894](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5662552879bc013e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_adv_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)

- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5990)

  alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

  **Call shape [`local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5990):**

  ```lm2
  ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1520)

  Source: [nnom_local.c:1518](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1518) · [nnom_local.h:405](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d6b156f6fa4bf2d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_adv_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L407)

- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5908)

  hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Call shape [`local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5908):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1337)

  Source: [nnom_local_q15.c:1333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1333) · [nnom_local.h:890](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f4e2f9cb4d15b702).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)

- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6068)

  hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Call shape [`local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6068):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1363)

  Source: [nnom_local.c:1359](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1359) · [nnom_local.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dcf8fd45aefc8217).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L413)

- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5916)

  hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

  **Call shape [`local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5916):**

  ```lm2
  ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1361)

  Source: [nnom_local_q15.c:1357](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1357) · [nnom_local.h:891](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_78619ad717deac22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)

- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6076)

  hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

  **Call shape [`local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6076):**

  ```lm2
  ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1387)

  Source: [nnom_local.c:1383](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1383) · [nnom_local.h:415](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfb7cef443388be2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L419)

- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5829)

  alpha in q7 format with dec_bit=7

  **Call shape [`local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5829):**

  ```lm2
  ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1409)

  Source: [nnom_local_q15.c:1408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1408) · [nnom_local.h:893](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b2ed661f65366bdc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_leaky_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)

- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6004)

  leaky relu

  **Call shape [`local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6004):**

  ```lm2
  ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1505)

  Source: [nnom_local.c:1504](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1504) · [nnom_local.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc063375ee6308c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_leaky_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L403)

- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5894)

  **Call shape [`local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5894):**

  ```lm2
  ml\nnom\local_relu_q15(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1397)

  Source: [nnom_local.h:892](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4ead1e2c9459960c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6054)

  relu

  **Call shape [`local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6054):**

  ```lm2
  ml\nnom\local_relu_q7(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1493)

  Source: [nnom_local.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L399) · [nnom_local.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b200530f3662577b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)

- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5929)

  **Call shape [`local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5929):**

  ```lm2
  ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1470)

  Source: [nnom_local.h:895](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_65b0a0ed56fddd45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6089)

  sigmoid

  **Call shape [`local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6089):**

  ```lm2
  ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1423)

  Source: [nnom_local.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L393) · [nnom_local.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_adc607277fd0289a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)

- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5936)

  **Call shape [`local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5936):**

  ```lm2
  ml\nnom\local_tanh_q15(input_data input_size input_int_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1475)

  Source: [nnom_local.h:896](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_847018e101398e20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6097)

  tanh

  **Call shape [`local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6097):**

  ```lm2
  ml\nnom\local_tanh_q7(input_data input_size input_int_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1456)

  Source: [nnom_local.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L396) · [nnom_local.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_06fc2f1eed57e910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)

<a id="example-capi_44616543c9845426"></a>
#### Call template: `ml\genann_act_linear`

The linear activation preserves 3.25 exactly.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ml\genann\const_genann: ann
        double: a
        return: double
        run:
            return: ml\genann_act_linear(ann a)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ann` | Borrowed pointer to a live genann fixture. The linear activation ignores this argument; no ownership is transferred. |
| `a` | `3.25` — Activation input. |

The check expects the native result: `3.25`.

[LMX example](../../docs/core_catalog/bindings/genann_genann.help.lm2#L55) · [LMX test](../../docs/core_catalog/bindings/genann_genann.help.lm2#L69)

Test execution status: `NOT_RUN`.

<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Input vector of `dim_vec` elements and equally sized softmax output. |
| `layer`, `config` | Normalization layer and its settings. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6457)

  **Call shape [`Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6457):**

  ```lm2
  ml\nnom\Softmax()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-35)

  Source: [nnom_softmax.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_46c5bc5403c19c25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L5028)

  This softmax is a copy from ARM CMSIS implimentation as it was efficient and written in pure-C. original implementation: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

  **Call shape [`local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L5028):**

  ```lm2
  ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1277)

  Source: [nnom_local_q15.c:1275](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1275) · [nnom_local.h:889](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_542cee777b1c4e32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_softmax_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)

- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5522)

  **Call shape [`local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5522):**

  ```lm2
  ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1300)

  Source: [nnom_local.h:391](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c02dcdd3d953a14c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_softmax_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6998)

  **Call shape [`softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6998):**

  ```lm2
  ml\nnom\softmax_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_softmax.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-64)

  Source: [nnom_softmax.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8769ba6aa8761aae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7004)

  method

  **Call shape [`softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7004):**

  ```lm2
  ml\nnom\softmax_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_softmax.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-76)

  Source: [nnom_softmax.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L35) · [nnom_softmax.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a726d091757f257c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6710)

  API

  **Call shape [`softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6710):**

  ```lm2
  ml\nnom\softmax_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_softmax.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-27)

  Source: [nnom_softmax.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L39) · [nnom_softmax.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_894971cd637f7729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-2"></a>
### Storage preparation and release

**Arguments:** `act`, `layer` — Activation object or layer whose allocated resources are released.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6763)

  activation delete

  **Call shape [`act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6763):**

  ```lm2
  ml\nnom\act_delete(input_act)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-119)

  Source: [nnom_activation.h:65](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L65) · [nnom_activation.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3df1ce437298ca0d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)

- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6808)

  activation takes act instance which is created. therefore, it must be free when activation is deleted. this is the callback in layer->free

  **Call shape [`activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6808):**

  ```lm2
  ml\nnom\activation_free(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_activation.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-125)

  Source: [nnom_activation.c:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L123) · [nnom_activation.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b56458dbcd3aa42c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: activation_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)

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

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4502)

  **Call shape [`AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4502):**

  ```lm2
  ml\nnom\AvgPool(input_k input_s input_pad_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_avgpool.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-52)

  Source: [nnom_avgpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f4a4d356e5c989d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6148)

  -- NN Constructers -- conv2d

  **Call shape [`Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6148):**

  ```lm2
  ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-108)

  Source: [nnom_conv2d.c:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L105) · [nnom_layers.h:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d1bac98886729aeb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L6160)

  deconv2d

  **Call shape [`Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L6160):**

  ```lm2
  ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d_trans.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-36)

  Source: [nnom_layers.h:110](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L110) · [nnom_conv2d_trans.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d017fa14440f2d0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6182)

  depthwise_convolution

  **Call shape [`DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6182):**

  ```lm2
  ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dw_conv2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-40)

  Source: [nnom_layers.h:114](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L114) · [nnom_dw_conv2d.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_84f445aaa4dd0370).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6437)

  **Call shape [`GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6437):**

  ```lm2
  ml\nnom\GlobalAvgPool()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_global_pool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-72)

  Source: [nnom_global_pool.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_52283d103261f5b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6442)

  **Call shape [`GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6442):**

  ```lm2
  ml\nnom\GlobalMaxPool()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_global_pool.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-56)

  Source: [nnom_global_pool.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e7bdd389c54ea719).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6447)

  **Call shape [`GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6447):**

  ```lm2
  ml\nnom\GlobalSumPool()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_global_pool.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-89)

  Source: [nnom_global_pool.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f5a472fcb20d0c81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4510)

  Pooling

  **Call shape [`MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4510):**

  ```lm2
  ml\nnom\MaxPool(input_k input_s input_pad_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_maxpool.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-50)

  Source: [nnom_layers.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L77) · [nnom_maxpool.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e883d751f3e36176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4517)

  **Call shape [`SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4517):**

  ```lm2
  ml\nnom\SumPool(input_k input_s input_pad_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_sumpool.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-46)

  Source: [nnom_sumpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_65ea572fc88567fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6829)

  **Call shape [`avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6829):**

  ```lm2
  ml\nnom\avgpool_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_avgpool.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-82)

  Source: [nnom_avgpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b4b6b3f2cea7c431).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6665)

  API

  **Call shape [`avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6665):**

  ```lm2
  ml\nnom\avgpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_avgpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-27)

  Source: [nnom_avgpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L38) · [nnom_avgpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a7f1d37a6e29cf51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6856)

  method

  **Call shape [`conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6856):**

  ```lm2
  ml\nnom\conv2d_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-250)

  Source: [nnom_conv2d.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L66) · [nnom_conv2d.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a93424a245a88ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6517)

  API

  **Call shape [`conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6517):**

  ```lm2
  ml\nnom\conv2d_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-29)

  Source: [nnom_conv2d.c:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L28) · [nnom_conv2d.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0d261bbe71c3ffac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6867)

  method

  **Call shape [`conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6867):**

  ```lm2
  ml\nnom\conv2d_trans_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d_trans.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-108)

  Source: [nnom_conv2d_trans.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L36) · [nnom_conv2d_trans.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5c9a262844cf3f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6523)

  API

  **Call shape [`conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6523):**

  ```lm2
  ml\nnom\conv2d_trans_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d_trans.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-23)

  Source: [nnom_conv2d_trans.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L43) · [nnom_conv2d_trans.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9bd9e56452ec791a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6917)

  **Call shape [`dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6917):**

  ```lm2
  ml\nnom\dw_conv2d_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dw_conv2d.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-95)

  Source: [nnom_dw_conv2d.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_627b5df4b8d7471a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6529)

  API

  **Call shape [`dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6529):**

  ```lm2
  ml\nnom\dw_conv2d_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dw_conv2d.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-27)

  Source: [nnom_dw_conv2d.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L35) · [nnom_dw_conv2d.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_107c8e98a8918a2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6572)

  **Call shape [`global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6572):**

  ```lm2
  ml\nnom\global_avgpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_global_pool.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-33)

  Source: [nnom_global_pool.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5913414ae700843a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6578)

  API

  **Call shape [`global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6578):**

  ```lm2
  ml\nnom\global_maxpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_global_pool.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-23)

  Source: [nnom_global_pool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L40) · [nnom_global_pool.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d037d947e3ca8563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6583)

  **Call shape [`global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6583):**

  ```lm2
  ml\nnom\global_sumpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_global_pool.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-44)

  Source: [nnom_global_pool.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_916786ad1381f1d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L545)

  **Call shape [`kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L545):**

  ```lm2
  ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-673)

  Source: [kann.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_871b7681e5076004).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L532)

  **Call shape [`kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L532):**

  ```lm2
  ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-672)

  Source: [kann.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_cfa57dfb5e831ff7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4653)

  **Call shape [`local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4653):**

  ```lm2
  ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-65)

  Source: [nnom_local.h:543](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543) · [nnom_local.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1bed58d69db1baf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543)

- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4672)

  **Call shape [`local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4672):**

  ```lm2
  ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-21)

  Source: [nnom_local.h:527](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527) · [nnom_local.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5752fc759755568a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527)

- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5149)

  **Call shape [`local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5149):**

  ```lm2
  ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-67)

  Source: [nnom_local.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83) · [nnom_local.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f1fee081f3f8de6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83)

- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5169)

  Those functions/tables below are partially modifed from CMSIS-NN lib https://github.com/ARM-software/CMSIS_5

  **Call shape [`local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5169):**

  ```lm2
  ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-23)

  Source: [nnom_local.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L64) · [nnom_local.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fa7b98d5cce8863b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)

- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4488)

  **Call shape [`local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4488):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-604)

  Source: [nnom_local.h:692](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692) · [nnom_local.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d856c336749a3fe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_conv_trans_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692)

- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4437)

  **Call shape [`local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4437):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-605)

  Source: [nnom_local.h:233](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233) · [nnom_local.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a270b6ea6a5b79aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_conv_trans_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233)

- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4931)

  **Call shape [`local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4931):**

  ```lm2
  ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-497)

  Source: [nnom_local.h:667](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667) · [nnom_local.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfda8a7e6afdaeb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667)

- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5428)

  **Call shape [`local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5428):**

  ```lm2
  ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-497)

  Source: [nnom_local.h:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208) · [nnom_local.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_efe2b540a0a51020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208)

- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4958)

  **Call shape [`local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4958):**

  ```lm2
  ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-420)

  Source: [nnom_local.h:643](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643) · [nnom_local.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_aae3cce675cf2043).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643)

- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5455)

  **Call shape [`local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5455):**

  ```lm2
  ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-421)

  Source: [nnom_local.h:183](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183) · [nnom_local.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a70ab1e9c57dd75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183)

- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4985)

  **Call shape [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4985):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-796)

  Source: [nnom_local.h:739](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739) · [nnom_local.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d2897f108f255f7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739)

- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5482)

  **Call shape [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5482):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-794)

  Source: [nnom_local.h:280](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280) · [nnom_local.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7fc4c3d2e3704bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280)

- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5012)

  **Call shape [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5012):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-724)

  Source: [nnom_local.h:714](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714) · [nnom_local.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_21748bc3c4387762).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714)

- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5509)

  **Call shape [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5509):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-722)

  Source: [nnom_local.h:255](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255) · [nnom_local.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f7c0467fd2f7dc53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255)

- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4786)

  **Call shape [`local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4786):**

  ```lm2
  ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-156)

  Source: [nnom_local.h:574](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574) · [nnom_local.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_408d82f162886641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574)

- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4804)

  **Call shape [`local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4804):**

  ```lm2
  ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-112)

  Source: [nnom_local.h:559](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559) · [nnom_local.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f443cabe83bb9114).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559)

- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5204)

  **Call shape [`local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5204):**

  ```lm2
  ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-158)

  Source: [nnom_local.h:115](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115) · [nnom_local.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4ffc1ce146e3a577).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115)

- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5223)

  modified from CMSIS-NN test_ref

  **Call shape [`local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5223):**

  ```lm2
  ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-114)

  Source: [nnom_local.h:99](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L99) · [nnom_local.h:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4adb7d56989960f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)

- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4691)

  **Call shape [`local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4691):**

  ```lm2
  ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-277)

  Source: [nnom_local.h:605](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605) · [nnom_local.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_40b437190c6ce622).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605)

- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4710)

  **Call shape [`local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4710):**

  ```lm2
  ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-203)

  Source: [nnom_local.h:589](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589) · [nnom_local.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a90846fde5fd2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589)

- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5241)

  **Call shape [`local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5241):**

  ```lm2
  ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-279)

  Source: [nnom_local.h:145](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145) · [nnom_local.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fc4cd25a95722229).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145)

- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5259)

  **Call shape [`local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5259):**

  ```lm2
  ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-206)

  Source: [nnom_local.h:130](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130) · [nnom_local.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b060a1ac8c5c4e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130)

- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6957)

  **Call shape [`maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6957):**

  ```lm2
  ml\nnom\maxpool_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_maxpool.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-134)

  Source: [nnom_maxpool.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a5a2f23e1621dee7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6671)

  API

  **Call shape [`maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6671):**

  ```lm2
  ml\nnom\maxpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_maxpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-27)

  Source: [nnom_maxpool.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L55) · [nnom_maxpool.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0b65c94c7823725a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7021)

  sum pooling, dynamic change Q format, must be used in the last layer before softmax in current version

  **Call shape [`sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7021):**

  ```lm2
  ml\nnom\sumpool_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_sumpool.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-73)

  Source: [nnom_sumpool.c:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_sumpool.c#L72) · [nnom_sumpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fdc32026d48dbc88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6677)

  API

  **Call shape [`sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6677):**

  ```lm2
  ml\nnom\sumpool_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_sumpool.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-22)

  Source: [nnom_sumpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L38) · [nnom_sumpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9ef586fe6bf43d25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `layer`, `in` | Existing layer or input node when constructing a convolution layer. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Filter count, kernel dimensions and input length. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Stride, edge padding and dilation along the relevant axes. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6824)

  **Call shape [`avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6824):**

  ```lm2
  ml\nnom\avgpool_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_avgpool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-65)

  Source: [nnom_layers.h:143](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b315f5ec8287d934).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251)

  method

  **Call form `avgpooling_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_avgpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L34) · [nnom_avgpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6845)

  **Call shape [`conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6845):**

  ```lm2
  ml\nnom\conv2d_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-196)

  Source: [nnom_conv2d.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bc35a819feb51921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6861)

  **Call shape [`conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6861):**

  ```lm2
  ml\nnom\conv2d_trans_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d_trans.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-60)

  Source: [nnom_conv2d_trans.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8bd5c8a849d86c56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6201)

  utils

  **Call shape [`conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6201):**

  ```lm2
  ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-183)

  Source: [nnom_conv2d.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L181) · [nnom_conv2d.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_032f6e5c78f77aff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6211)

  utils

  **Call shape [`conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6211):**

  ```lm2
  ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d_trans.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-52)

  Source: [nnom_conv2d_trans.c:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d_trans.c#L49) · [nnom_conv2d_trans.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5effbaa04c5f3e97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6912)

  method

  **Call shape [`dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6912):**

  ```lm2
  ml\nnom\dw_conv2d_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dw_conv2d.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-53)

  Source: [nnom_dw_conv2d.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L31) · [nnom_dw_conv2d.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6b140c4bff2eac4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6934)

  method

  **Call shape [`global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6934):**

  ```lm2
  ml\nnom\global_pool_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_global_pool.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-106)

  Source: [nnom_global_pool.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L37) · [nnom_global_pool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_905a1895b075a791).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1222)

  **Call shape [`kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1222):**

  ```lm2
  ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-756)

  Source: [kann.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ebe1036791aff840).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1269)

  **Call shape [`kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1269):**

  ```lm2
  ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-749)

  Source: [kann.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7d31f94c2ec246a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6952)

  method

  **Call shape [`maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6952):**

  ```lm2
  ml\nnom\maxpool_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_maxpool.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-101)

  Source: [nnom_maxpool.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L51) · [nnom_maxpool.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a220b2beb5d5ba6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7015)

  method

  **Call shape [`sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7015):**

  ```lm2
  ml\nnom\sumpool_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_sumpool.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-60)

  Source: [nnom_sumpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L34) · [nnom_sumpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d48fceb1a8b718ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-3"></a>
### Storage preparation and release

**Arguments:** `layer` — Convolution layer whose work storage is released.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6850)

  **Call shape [`conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6850):**

  ```lm2
  ml\nnom\conv2d_free(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_conv2d.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-237)

  Source: [nnom_conv2d.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ca165b49f3865489).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `cell`, `layer`, `config` | Recurrent cell/layer and configuration. |
| `in`, `h0`, `n1`, `rnn_flag` | Input node, initial hidden state, neuron count and recurrence mode. |
| `offset`, `par` | Offset and parameter array when constructing a layer from existing weights. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7141)

  the state buffer and computational buffer shape of the cell

  **Call shape [`gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7141):**

  ```lm2
  ml\nnom\gru_cell_build(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_gru_cell.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-59)

  Source: [nnom_gru_cell.c:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_gru_cell.c#L58) · [nnom_gru_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cead04f548dd7a16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7146)

  **Call shape [`gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7146):**

  ```lm2
  ml\nnom\gru_cell_free(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_gru_cell.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-53)

  Source: [nnom_gru_cell.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4d6be1710260f93d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7151)

  **Call shape [`gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7151):**

  ```lm2
  ml\nnom\gru_cell_run(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [nnom_gru_cell.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-119) · [nnom_gru_cell.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-231)

  Source: [nnom_gru_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f6c4ee06d263f9bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6594)

  gru

  **Call shape [`gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6594):**

  ```lm2
  ml\nnom\gru_cell_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_gru_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-27)

  Source: [nnom_gru_cell.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L49) · [nnom_gru_cell.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2b8e9b65e34516af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1135)

  **Call shape [`kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1135):**

  ```lm2
  ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-694)

  Source: [kann.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ddaf17ea1b0d3ae3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_gru](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1063)

  **Call shape [`kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1063):**

  ```lm2
  ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-619)

  Source: [kann.h:230](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_cd5a75817eead49e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_gru2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1142)

  **Call shape [`kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1142):**

  ```lm2
  ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-707)

  Source: [kann.h:212](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_84523910109e65c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_lstm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1149)

  **Call shape [`kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1149):**

  ```lm2
  ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-686)

  Source: [kann.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e9efbc4031a6bc95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_rnn](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1072)

  **Call shape [`kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1072):**

  ```lm2
  ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-601)

  Source: [kann.h:229](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1b39da2d0e0285b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_rnn2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1816)

  **Call shape [`kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1816):**

  ```lm2
  ml\kann\kann_rnn_end(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-218)

  Source: [kann.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9a5589fb03d23b7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_rnn_end](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1822)

  Get an RNN ready for continuous feeding

  **Call shape [`kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1822):**

  ```lm2
  ml\kann\kann_rnn_start(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-202)

  Source: [kann.h:173](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L173) · [kann.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_93e9f7f09fae7151).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_rnn_start](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7156)

  **Call shape [`lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7156):**

  ```lm2
  ml\nnom\lstm_cell_free(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_lstm_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-57)

  Source: [nnom_lstm_cell.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f44b3b92028ee8aa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7162)

  the state buffer and computational buffer shape of the cell

  **Call shape [`lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7162):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_build(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_lstm_cell.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-87)

  Source: [nnom_lstm_cell.c:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L86) · [nnom_lstm_cell.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bce640b5ca2ea43a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7168)

  Q7 input output Q7 weights Q15 states and intermediate buffer

  **Call shape [`lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7168):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_run(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [nnom_lstm_cell.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-121) · [nnom_lstm_cell.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-230)

  Source: [nnom_lstm_cell.c:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L118) · [nnom_lstm_cell.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_44b0f0afab157e7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6633)

  LSTM

  **Call shape [`lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6633):**

  ```lm2
  ml\nnom\lstm_cell_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_lstm_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-30)

  Source: [nnom_lstm_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L27) · [nnom_lstm_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_235e70255d7117bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6983)

  **Call shape [`rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6983):**

  ```lm2
  ml\nnom\rnn_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_rnn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-85)

  Source: [nnom_rnn.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5fe943347f07293d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6988)

  **Call shape [`rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6988):**

  ```lm2
  ml\nnom\rnn_free(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_rnn.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-72)

  Source: [nnom_rnn.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5db5e62420f1d8c5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6993)

  **Call shape [`rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6993):**

  ```lm2
  ml\nnom\rnn_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_rnn.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-135)

  Source: [nnom_rnn.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9a63beb3031bf751).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5719)

  rnn layer

  **Call shape [`rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5719):**

  ```lm2
  ml\nnom\rnn_s(input_cell input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_rnn.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-27)

  Source: [nnom_rnn.c:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_rnn.c#L26) · [nnom_rnn.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3f3e7ecf1eef7dd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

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

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6427)

  **Call shape [`BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6427):**

  ```lm2
  ml\nnom\BaseLayer()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nnom_baselayer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-32)

  Source: [nnom_baselayer.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_879a6f3c3a9ac4b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L6112)

  fully connected, dense

  **Call shape [`Dense`](../../docs/core_catalog/bindings/ml.lm2#L6112):**

  ```lm2
  ml\nnom\Dense(input_output_unit input_w input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dense.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-72)

  Source: [nnom_layers.h:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L118) · [nnom_dense.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b5a683238367e985).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L4530)

  Layer APIs ****** (a summary for each individual layer's files)

  **Call shape [`Input`](../../docs/core_catalog/bindings/ml.lm2#L4530):**

  ```lm2
  ml\nnom\Input(input_input_shape input_p_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_input.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-73)

  Source: [nnom_layers.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L70) · [nnom_input.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b3305d4318f040dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L4541)

  **Call shape [`Output`](../../docs/core_catalog/bindings/ml.lm2#L4541):**

  ```lm2
  ml\nnom\Output(input_output_shape input_p_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_output.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-37)

  Source: [nnom_output.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7b968485d5f1165c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6622)

  API

  **Call shape [`baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6622):**

  ```lm2
  ml\nnom\baselayer_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_baselayer.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-24)

  Source: [nnom_baselayer.c:22](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L22) · [nnom_baselayer.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_85e99524301a214e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7325)

  check version

  **Call shape [`check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7325):**

  ```lm2
  ml\nnom\check_model_version(input_model_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1091)

  Source: [nnom.h:401](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L401) · [nnom.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b59815fbe3f89038).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: check_model_version](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)

- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L6884)

  method

  **Call shape [`default_build`](../../docs/core_catalog/bindings/ml.lm2#L6884):**

  ```lm2
  ml\nnom\default_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_baselayer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-64)

  Source: [nnom_baselayer.c:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L61) · [nnom_baselayer.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ec892534d84d7f2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6895)

  **Call shape [`dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6895):**

  ```lm2
  ml\nnom\dense_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dense.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-138)

  Source: [nnom_dense.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_261d3653ea76cab2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6906)

  **Call shape [`dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6906):**

  ```lm2
  ml\nnom\dense_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dense.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-190)

  Source: [nnom_dense.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d88ace2fc91d6e4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6551)

  API

  **Call shape [`dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6551):**

  ```lm2
  ml\nnom\dense_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dense.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-27)

  Source: [nnom_dense.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L55) · [nnom_dense.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_17718a848611767f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131)

  **Call shape [`forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131):**

  ```lm2
  ml\afan_neural_network\forward_propagation(input_network input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-145)

  Source: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_ed0faad8871e1ca0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L6940)

  method

  **Call shape [`input_build`](../../docs/core_catalog/bindings/ml.lm2#L6940):**

  ```lm2
  ml\nnom\input_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_input.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-111)

  Source: [nnom_input.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L44) · [nnom_input.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_eada87de9c55a63c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L6946)

  run

  **Call shape [`input_run`](../../docs/core_catalog/bindings/ml.lm2#L6946):**

  ```lm2
  ml\nnom\input_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_input.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-126)

  Source: [nnom_layers.h:151](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L151) · [nnom_input.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_365637df43c4e0d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L6605)

  API

  **Call shape [`input_s`](../../docs/core_catalog/bindings/ml.lm2#L6605):**

  ```lm2
  ml\nnom\input_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_input.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-22)

  Source: [nnom_input.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L48) · [nnom_input.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_797ff6c24f1b6fac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1096)

  **Call shape [`kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1096):**

  ```lm2
  ml\kann\kann_layer_dense(input_in input_n1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-682)

  Source: [kann.h:208](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5937fef36b75437e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dense](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1031)

  **Call shape [`kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1031):**

  ```lm2
  ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-568)

  Source: [kann.h:226](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_f1ef295ef8008cfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dense2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1084)

  **Call shape [`kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1084):**

  ```lm2
  ml\kann\kann_layer_dropout(input_t input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-683)

  Source: [kann.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9fa3884abd5fdc76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L1015)

  **Call shape [`kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L1015):**

  ```lm2
  ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-578)

  Source: [kann.h:227](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d785943dd9d0e262).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dropout2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L517)

  common layers

  **Call shape [`kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L517):**

  ```lm2
  ml\kann\kann_layer_input(input_n1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-675)

  Source: [kann.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L206) · [kann.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_3b7ed1a0529eb21b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_input](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5673)

  compile as functional model

  **Call shape [`model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5673):**

  ```lm2
  ml\nnom\model_compile(input_m input_input input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-923)

  Source: [nnom.c:920](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L920) · [nnom.h:395](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6f9957fd5ab7ac5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L396)

- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7091)

  **Call shape [`model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7091):**

  ```lm2
  ml\nnom\model_io_format(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-376)

  Source: [nnom_utils.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4af639a35d49546d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L7065)

  run a prediction

  **Call shape [`model_run`](../../docs/core_catalog/bindings/ml.lm2#L7065):**

  ```lm2
  ml\nnom\model_run(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1070)

  Source: [nnom.c:1069](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1069) · [nnom.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bfc2dba0cdc0c6c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L398)

- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5640)

  callback, called after each layer has finished the calculation. this callback must return NN_SUCCESS for continually run the model. otherwise, model will be returned with the ERROR code. this function return NN_LENGTH_ERROR if the callback is already set to other.

  **Call shape [`model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5640):**

  ```lm2
  ml\nnom\model_set_callback(input_m input_layer_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1076)

  Source: [nnom.c:1075](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1075) · [nnom.h:404](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfe9fa3a0141f2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_set_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L407)

- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7096)

  **Call shape [`model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7096):**

  ```lm2
  ml\nnom\model_stat(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-338)

  Source: [nnom_utils.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_32bbf2f276fc0b62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L7055)

  Model APIs create or init a model

  **Call shape [`new_model`](../../docs/core_catalog/bindings/ml.lm2#L7055):**

  ```lm2
  ml\nnom\new_model(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-271)

  Source: [nnom.c:270](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L270) · [nnom.h:390](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_498bf0d217341b38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: new_model](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L392)

- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5688)

  -------------------------------

  **Call shape [`nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5688):**

  ```lm2
  ml\nnom\nnom_predict(input_m input_label input_prob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-258)

  Source: [nnom_utils.c:256](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L256) · [nnom_utils.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9bb8b97fe73956c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce)

  method

  **Call form `output_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_output.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L31) · [nnom_output.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L6967)

  **Call shape [`output_run`](../../docs/core_catalog/bindings/ml.lm2#L6967):**

  ```lm2
  ml\nnom\output_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_output.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-51)

  Source: [nnom_output.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a9a3ade886a2bd94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L6611)

  API

  **Call shape [`output_s`](../../docs/core_catalog/bindings/ml.lm2#L6611):**

  ```lm2
  ml\nnom\output_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_output.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-23)

  Source: [nnom_output.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L35) · [nnom_output.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ecbc3275ff6b24d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5658)

  create a prediction input model, the buf pointer to the softwmax output (Temporary, this can be extract from model) the size of softmax output (the num of lable) the top k that wants to record.

  **Call shape [`prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5658):**

  ```lm2
  ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-64)

  Source: [nnom_utils.c:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L60) · [nnom_utils.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b25a2c00478f9bf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7112)

  to mark prediction finished

  **Call shape [`prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7112):**

  ```lm2
  ml\nnom\prediction_end(input_pre)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-166)

  Source: [nnom_utils.h:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L60) · [nnom_utils.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3089477e869b9d37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7118)

  print matrix

  **Call shape [`prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7118):**

  ```lm2
  ml\nnom\prediction_matrix(input_pre)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-178)

  Source: [nnom_utils.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L66) · [nnom_utils.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_184b12dbf19edc84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5706)

  after a new data is set in input feed data to prediction input the current label, (range from 0 to total number of label -1) (the current input data should be set by user manully to the input buffer of the model.)

  **Call shape [`prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5706):**

  ```lm2
  ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-88)

  Source: [nnom_utils.c:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L84) · [nnom_utils.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9d79686e9c412ecd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7130)

  print top-k

  **Call shape [`prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7130):**

  ```lm2
  ml\nnom\prediction_top_k(input_pre)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-209)

  Source: [nnom_utils.c:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L208) · [nnom_utils.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab902d08ea3043b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7743)

  **Call shape [`xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7743):**

  ```lm2
  ml\tinn\xtpredict(input_arg1 input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-97)

  Source: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_443aee4db27f1894).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtpredict](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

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

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4386)

  Lambda Layers

  **Call shape [`Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4386):**

  ```lm2
  ml\nnom\Lambda(input_run input_build input_free input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_lambda.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-35)

  Source: [nnom_lambda.c:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lambda.c#L34) · [nnom_layers.h:122](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_777da4b86c1089c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L7314)

  **Call shape [`border`](../../docs/core_catalog/bindings/ml.lm2#L7314):**

  ```lm2
  ml\nnom\border(input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-49)

  Source: [nnom_layers.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0a0a3d75f0798008).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60)

  **LMX example:**

  ```lm2
  ml\afan_neural_network\compute_error(3.0 1.0)
  ```

  Source-grounded example from the component help. Expected result: 2.0. Execution: NOT_RUN.

  **Call shape [`compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60):**

  ```lm2
  ml\afan_neural_network\compute_error(input_output input_expected_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-141)

  Source: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_c55981e6d1e00d43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L109)

  Created by afan on 2024/7/6.

  **Call shape [`create_network`](../../docs/core_catalog/bindings/ml.lm2#L109):**

  ```lm2
  ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-7)

  Source: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_f72c89f5c15a80d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L6890)

  simply copy input to output

  **Call shape [`default_run`](../../docs/core_catalog/bindings/ml.lm2#L6890):**

  ```lm2
  ml\nnom\default_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_baselayer.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-83)

  Source: [nnom_baselayer.c:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L82) · [nnom_baselayer.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ed2c8d1a532ba749).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L7258)

  **Call shape [`dilation`](../../docs/core_catalog/bindings/ml.lm2#L7258):**

  ```lm2
  ml\nnom\dilation(input_h input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-44)

  Source: [nnom_layers.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2a1530d01bb3eea1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L367)

  Runs the feedforward algorithm to calculate the ann's output.

  **Call shape [`genann_run`](../../docs/core_catalog/bindings/ml.lm2#L367):**

  ```lm2
  ml\genann\genann_run(input_ann input_inputs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-213)

  Source: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_572c79736224574c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_run](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L144)

  **Call shape [`initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L144):**

  ```lm2
  ml\afan_neural_network\initialize_weights(input_network input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

  Source: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49) · [neural_network.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_6a8dea120ad65df6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L4604)

  this function has to be used while assign a io for a layer. because the io needs to know who is its owner.

  **Call shape [`io_init`](../../docs/core_catalog/bindings/ml.lm2#L4604):**

  ```lm2
  ml\nnom\io_init(input_owner_layer input_io)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-61)

  Source: [nnom_layers.c:59](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L59) · [nnom_layers.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5b1bb39781799f1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1512)

  **Call shape [`kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1512):**

  ```lm2
  ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-192)

  Source: [kann.h:135](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_fefcdd6be914f756).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_eval](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1796)

  **Call shape [`kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1796):**

  ```lm2
  ml\kann\kann_eval_out(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-427) · [kann.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-468)

  Source: [kann.h:136](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_56a585a92fab5895).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_eval_out](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L7264)

  **Call shape [`kernel`](../../docs/core_catalog/bindings/ml.lm2#L7264):**

  ```lm2
  ml\nnom\kernel(input_h input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-36)

  Source: [nnom_layers.h:29](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1556cf05071b30c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L5083)

  original implementation this support none bias, the it will perform like a dot. set the `bias=NULL` to work

  **Call shape [`local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L5083):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236)

  Source: [nnom_local.h:827](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L827) · [nnom_local.h:830](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8afbdfa0d3fbb5bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_mat_q7_vec_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)

- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5096)

  **Call shape [`local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5096):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local_q15.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

  Source: [nnom_local.h:842](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_68d40c0480e847a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_mat_q7_vec_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842)

- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5578)

  **Call shape [`local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5578):**

  ```lm2
  ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264)

  Source: [nnom_local.h:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363) · [nnom_local.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2a6f974d7f1c7032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363)

- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5591)

  **Call shape [`local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5591):**

  ```lm2
  ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138)

  Source: [nnom_local.h:353](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353) · [nnom_local.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_befe592940661307).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353)

- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7071)

  compile as sequencial model

  **Call shape [`sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7071):**

  ```lm2
  ml\nnom\sequencial_compile(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-999)

  Source: [nnom.c:997](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L997) · [nnom.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_faa7662c5e79e3f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: sequencial_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L394)

- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7185)

  def call(self, inputs, states, training=None): prev_output = states[0] if nest.is_sequence(states) else states

  **Call shape [`simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7185):**

  ```lm2
  ml\nnom\simple_cell_run(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_simple_cell.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-115)

  Source: [nnom_simple_cell.c:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L100) · [nnom_simple_cell.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc6075cbe9470eea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L7270)

  **Call shape [`stride`](../../docs/core_catalog/bindings/ml.lm2#L7270):**

  ```lm2
  ml\nnom\stride(input_h input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-40)

  Source: [nnom_layers.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6eac59a1f4032499).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7033)

  up sampling, or so called unpooling

  **Call shape [`upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7033):**

  ```lm2
  ml\nnom\upsample_run(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_upsample.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-88)

  Source: [nnom_upsample.c:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L87) · [nnom_upsample.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_43c8894fda28ba9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_c55981e6d1e00d43"></a>
#### Example: `ml\compute_error`

Outputs 3 and 1 have half-squared error 2; matching outputs have error zero.

```lm2
Examples:
    usage:
        double: output 3.0
        double: expected_output 1.0
        return: double
        run:
            return: ml\compute_error(output expected_output)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_micro_mlp_afan_neural_network\Examples\usage\run()
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `output` | `3.0` — Actual output. |
| `expected_output` | `1.0` — Desired output. |

The check expects the native result: `2.0`.

[LMX example](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L63)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `3.0 1.0` | `2.0` |
| `0.5 0.5` | `0.0` |

<a id="family-allocate-4"></a>
### Storage preparation and release

**Arguments:** `m`, `layer`, `network`, `pre` — Model, layer or associated state to shut down and release.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6901)

  method

  **Call shape [`dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6901):**

  ```lm2
  ml\nnom\dense_free(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_dense.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-177)

  Source: [nnom_dense.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L50) · [nnom_dense.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_20b4e6c59593f34b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L182)

  **Call shape [`free_network`](../../docs/core_catalog/bindings/ml.lm2#L182):**

  ```lm2
  ml\afan_neural_network\free_network(input_network)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-188)

  Source: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_c8c0c1b569cb694b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7080)

  delete model.

  **Call shape [`model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7080):**

  ```lm2
  ml\nnom\model_delete(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-374)

  Source: [nnom.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L399) · [nnom.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4189e7286b35f95d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)

- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7086)

  delete callback.

  **Call shape [`model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7086):**

  ```lm2
  ml\nnom\model_delete_callback(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1086)

  Source: [nnom.c:1085](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1085) · [nnom.h:408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1c37a8f442aa98db).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_delete_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L409)

- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7106)

  free all resources

  **Call shape [`prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7106):**

  ```lm2
  ml\nnom\prediction_delete(input_pre)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_utils.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-173)

  Source: [nnom_utils.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L63) · [nnom_utils.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_212adfbffe9e46c0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-data-2"></a>
### Data and serialization

**Arguments:** `network`, `filename` — Network and filename; saving reads the network and loading creates it from the file.

- [`ml\load_network`](../../docs/core_catalog/bindings/ml.lm2#L48)

  **Call shape [`load_network`](../../docs/core_catalog/bindings/ml.lm2#L48):**

  ```lm2
  ml\afan_neural_network\load_network(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-231)

  Source: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_6dd628d2b2abb103).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L120)

  **Call shape [`save_network`](../../docs/core_catalog/bindings/ml.lm2#L120):**

  ```lm2
  ml\afan_neural_network\save_network(input_network input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-201)

  Source: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_f698e816fb4822c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="family-nn-shape-2"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `h`, `w`, `c` | Height, width and channels; tensor size is `h × w × c`. |
| `s` | Shape structure whose element count is computed. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L7284)

  properties

  **Call shape [`shape`](../../docs/core_catalog/bindings/ml.lm2#L7284):**

  ```lm2
  ml\nnom\shape(input_h input_w input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-28)

  Source: [nnom_layers.h:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L27) · [nnom_layers.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_273b1942fcbf1f15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6743)

  nnom_qformat_t qformat(int8_t m, int8_t n);

  **Call shape [`shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6743):**

  ```lm2
  ml\nnom\shape_size(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_layers.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-21)

  Source: [nnom_layers.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L33) · [nnom_layers.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc6db9b05e593795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_dc6db9b05e593795"></a>
#### Call template: `ml\shape_size`

Calculate the scalar element count for height 2, width 3, channels 4.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ml\nnom\nnom_3d_shape_t: s
        return: size_t
        run:
            return: ml\shape_size(s)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `s` | A live native nnom_3d_shape_t with h=2, w=3, c=4, created with shape(2,3,4) or the equivalent admitted native initializer. |

Conditions of this example:

- All dimensions are small enough that their product fits size_t.
- shape_size borrows the shape and does not allocate a tensor.

The check expects the native result: `24`.

[LMX example](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L61)

Test execution status: `NOT_RUN`.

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

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L157)

  **Call shape [`backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L157):**

  ```lm2
  ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-160)

  Source: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_e56fc63f281e8470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L173)

  **Call shape [`compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L173):**

  ```lm2
  ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

  Source: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54) · [neural_network.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_4c5c719b086d7fe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92)

  **Call shape [`compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92):**

  ```lm2
  ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [neural_network.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-127)

  Source: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_abaccd0c59cda47f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L383)

  Does a single backprop update.

  **Call shape [`genann_train`](../../docs/core_catalog/bindings/ml.lm2#L383):**

  ```lm2
  ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-291)

  Source: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_eccad1895adfca02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_train](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1348)

  **Call shape [`kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1348):**

  ```lm2
  ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-944)

  Source: [kann.h:234](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a12f82b2fd77319c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_train_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1377)

  operations on network with a single input node and a single output node

  **Call shape [`kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1377):**

  ```lm2
  ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-854)

  Source: [kann.c:850](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L850) · [kann.h:232](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_768441b83edb91f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_train_fnn1b](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)

- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7759)

  **Call shape [`xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7759):**

  ```lm2
  ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-104)

  Source: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_4fb2d4d5251fa733).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xttrain](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Call template: `ml\xttrain`

A 1-1-1 network with zero weights and biases predicts 0.5; target 0.5 has zero error.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        ml\tinn\Tinn: arg1
        const_float_ptr: in
        const_float_ptr: tg
        float: rate
        return: float
        run:
            return: ml\xttrain(arg1 in tg rate)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | By-value Tinn for nips=1,nhid=1,nops=1,nb=2,nw=2; live float buffers w=[0,0], x=w+1, b=[0,0], h=[0],o=[0]. The fixture admits the real pointer-containing struct layout. |
| `in` | Readable one-element float array [0]. |
| `tg` | Readable one-element float array [0.5]. |
| `rate` | `0.0` — Use zero learning rate so this check does not update weights. |

Conditions of this example:

- Initialize the fixture deterministically; xtbuild randomizes weights and biases, so an unmodified random network does not satisfy this test.
- By-value Tinn copies do not clone its backing arrays; retain and release their ownership once.

The check expects the native result: `0.0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe the output buffer o[0] written by forward propagation. | `0.5` |

[LMX example](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L66) · [LMX test](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L88)

Test execution status: `NOT_RUN`.

<a id="family-graph"></a>
### Building a computation graph

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `w` | Input graph nodes, including operands and weights. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Operand/axis counts and dimensions, graph node/root counts or batch size, according to the constructor. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Strides, window sizes and boundary padding for spatial operations. |
| `v` | Leaf-node data array; its size follows the specified shape. |
| `fp` | Graph-serialization stream. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1637)

  f(x) = 1 - x

  **Call shape [`kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1637):**

  ```lm2
  ml\kann\kad_1minus(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-121) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_493263fca773885a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_1minus](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1721)

  operators taking two operands

  **Call shape [`kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1721):**

  ```lm2
  ml\kann\kad_add(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-102) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:147](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L147) · [kautodiff.h:148](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_80dab22db0aeaf31).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_add](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L776)

  operators taking an indefinite number of operands (e.g. pooling)

  **Call shape [`kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L776):**

  ```lm2
  ml\kann\kad_avg(input_n input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-240)

  Source: [kautodiff.h:187](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L187) · [kautodiff.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_6fc5b2ad9b567664).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_avg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1195)

  1D average pooling

  **Call shape [`kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1195):**

  ```lm2
  ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-216)

  Source: [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_0d27fe4c69897794).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_avg1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1728)

  binary cross-entropy for (0,1)

  **Call shape [`kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1728):**

  ```lm2
  ml\kann\kad_ce_bin(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-108) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1f4d7d8662a7a2f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_bin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1735)

  binary cross-entropy for (-1,1)

  **Call shape [`kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1735):**

  ```lm2
  ml\kann\kad_ce_bin_neg(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-109) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d1db985db8c3b958).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_bin_neg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1742)

  multi-class cross-entropy; x is the preidction and y is the truth

  **Call shape [`kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1742):**

  ```lm2
  ml\kann\kad_ce_multi(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-107) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a3b11324a4cc9e7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_multi](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1627)

  **Call shape [`kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1627):**

  ```lm2
  ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-125)

  Source: [kautodiff.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9d3550c78423a741).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_multi_weighted](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L818)

  **Call shape [`kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L818):**

  ```lm2
  ml\kann\kad_check_grad(input_n input_a input_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2407)

  Source: [kautodiff.h:224](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_aae615381212e700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_check_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L852)

  **Call shape [`kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L852):**

  ```lm2
  ml\kann\kad_clone(input_n input_v input_batch_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-698)

  Source: [kautodiff.h:140](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1c6ca95c37cb29f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1749)

  f(x,y) = x * y^T (column-wise matrix product; i.e. y is transposed)

  **Call shape [`kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1749):**

  ```lm2
  ml\kann\kad_cmul(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-105) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_95a3f31afcb314b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_cmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

- [`ml\kad_compile`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c)

  an alternative API to above

  **Call form `kad_compile`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-481)

  Source: [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_compile](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L999)

  Compile/linearize a computational graph

  **Result:** list of nodes, of size *n_node

  **Call shape [`kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L999):**

  ```lm2
  ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-432)

  Source: [kautodiff.c:431](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L431) · [kautodiff.h:89](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_edcf4e1e498559b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_compile_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)

- [`ml\kad_const`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd)

  a constant; no gradients computed; not unrolled

  **Call form `kad_const`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-43)

  Source: [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1301)

  1D convolution with weight flipped

  **Call shape [`kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1301):**

  ```lm2
  ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-194)

  Source: [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7b3d5a05d701bded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1322)

  2D convolution with weight matrix flipped

  **Call shape [`kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1322):**

  ```lm2
  ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-163)

  Source: [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8a9b2a5916660091).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L746)

  deallocate a compiled/linearized graph

  **Call shape [`kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L746):**

  ```lm2
  ml\kann\kad_delete(input_n input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-500)

  Source: [kautodiff.c:496](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L496) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7acc2c90845727a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1570)

  **Call shape [`kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1570):**

  ```lm2
  ml\kann\kad_drand(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1036)

  Source: [kautodiff.h:217](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_183edfa08931b8ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_drand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1575)

  **Call shape [`kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1575):**

  ```lm2
  ml\kann\kad_drand_normal(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1043)

  Source: [kautodiff.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8ed8aa4bf8d2484a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_drand_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1709)

  dropout at rate r

  **Call shape [`kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1709):**

  ```lm2
  ml\kann\kad_dropout(input_x input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-275)

  Source: [kautodiff.c:273](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L273) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8e7c0206ace0253f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L806)

  Compute the value at a node

  **Result:** a pointer to the value (pointing to kad_node_t::x, so don't call
  free() on it!)

  **Call shape [`kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L806):**

  ```lm2
  ml\kann\kad_eval_at(input_n input_a input_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-564)

  Source: [kautodiff.h:103](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L103) · [kautodiff.h:113](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_c064cb719c5aec17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_eval_at](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L752)

  **Call shape [`kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L752):**

  ```lm2
  ml\kann\kad_eval_marked(input_n input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-554)

  Source: [kautodiff.h:115](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_537e70060657cbbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_eval_marked](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1643)

  f(x) = exp(x)

  **Call shape [`kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1643):**

  ```lm2
  ml\kann\kad_exp(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-115) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e09e074b7201c279).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_exp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

- [`ml\kad_feed`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e)

  an input/output; no gradients computed; unrolled

  **Call form `kad_feed`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-51)

  Source: [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_feed](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L826)

  Compute gradient

  **Call shape [`kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L826):**

  ```lm2
  ml\kann\kad_grad(input_n input_a input_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-573)

  Source: [kautodiff.h:118](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L118) · [kautodiff.h:125](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bf54fd4d9e028445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1604)

  **Call shape [`kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1604):**

  ```lm2
  ml\kann\kad_len(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239)

  Source: [kautodiff.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7ad113e4ebee4519).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_len](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L923)

  **Call shape [`kad_load`](../../docs/core_catalog/bindings/ml.lm2#L923):**

  ```lm2
  ml\kann\kad_load(input_fp input__n_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-654)

  Source: [kautodiff.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1e57c1dc4f7e1a5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1649)

  f(x) = log(x)

  **Call shape [`kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1649):**

  ```lm2
  ml\kann\kad_log(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-114) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_72358cb238599186).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_log](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1204)

  1D max pooling

  **Call shape [`kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1204):**

  ```lm2
  ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-205)

  Source: [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_555b84f912adce3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1245)

  2D max pooling

  **Call shape [`kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1245):**

  ```lm2
  ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-174)

  Source: [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b7b6ab957e334eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1763)

  loss functions; output scalar

  **Call shape [`kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1763):**

  ```lm2
  ml\kann\kad_mse(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-110) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:155](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L155) · [kautodiff.h:156](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_397d0229a9f7e297).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_mse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1770)

  f(x,y) = x * y (generalized element-wise product)

  **Call shape [`kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1770):**

  ```lm2
  ml\kann\kad_mul(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-104) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ce1f500ab4ff820d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_mul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L735)

  **Call shape [`kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L735):**

  ```lm2
  ml\kann\kad_n_pivots(input_n_v input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-785)

  Source: [kautodiff.h:138](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b3accdba75eb3d12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_n_pivots](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L911)

  **Call shape [`kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L911):**

  ```lm2
  ml\kann\kad_print_graph(input_fp input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2369)

  Source: [kautodiff.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_dccb406a03bf0fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_print_graph](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1584)

  **Call shape [`kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1584):**

  ```lm2
  ml\kann\kad_rand(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1034)

  Source: [kautodiff.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_54617fea29b749fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_rand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1655)

  f(x) = max{0,x} (element-wise rectifier, aka ReLU)

  **Call shape [`kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1655):**

  ```lm2
  ml\kann\kad_relu(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-120) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e3ace1753ea180a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: kann: kad_relu](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1121)

  **Call shape [`kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1121):**

  ```lm2
  ml\kann\kad_reverse(input_x input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-346)

  Source: [kautodiff.h:202](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_533806aa41edf27e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reverse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1552)

  random number generator

  **Call shape [`kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1552):**

  ```lm2
  ml\kann\kad_rng()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kautodiff.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1025)

  Source: [kautodiff.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L213) · [kautodiff.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7ebca89b3babe0f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_rng](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1661)

  f(x) = x * r, where r is drawn from a standard normal distribution

  **Call shape [`kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1661):**

  ```lm2
  ml\kann\kad_sample_normal(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-283)

  Source: [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b54805fbdc7aaa3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sample_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L899)

  graph I/O

  **Call shape [`kad_save`](../../docs/core_catalog/bindings/ml.lm2#L899):**

  ```lm2
  ml\kann\kad_save(input_fp input_n_node input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-644)

  Source: [kautodiff.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L209) · [kautodiff.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8ca04975c53f90b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L677)

  **Call shape [`kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L677):**

  ```lm2
  ml\kann\kad_saxpy(input_n input_a input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-941)

  Source: [kautodiff.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_f5acc2ba3448dc12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_saxpy](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L866)

  f(x_1,...,x_n;i) = x_i (select pooling; -1 for the last)

  **Call shape [`kad_select`](../../docs/core_catalog/bindings/ml.lm2#L866):**

  ```lm2
  ml\kann\kad_select(input_n input_x input_which)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-244)

  Source: [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9edc40f460c113ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_select](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1667)

  f(x) = 1/(1+exp(-x)) (element-wise sigmoid)

  **Call shape [`kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1667):**

  ```lm2
  ml\kann\kad_sigm(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-118) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_eef0bca8b0e898ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sigm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1673)

  f(x) = sin(x)

  **Call shape [`kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1673):**

  ```lm2
  ml\kann\kad_sin(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-116) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd040247e2c7073a).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L716)

  total size of all constants

  **Call shape [`kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L716):**

  ```lm2
  ml\kann\kad_size_const(input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-522)

  Source: [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_487e691987a71e0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_size_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L723)

  miscellaneous operations on a compiled graph

  **Call shape [`kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L723):**

  ```lm2
  ml\kann\kad_size_var(input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-513)

  Source: [kautodiff.h:205](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L205) · [kautodiff.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_227a6b14a1d4413d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_size_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1685)

  operators taking one operand

  **Call shape [`kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1685):**

  ```lm2
  ml\kann\kad_square(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-117) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:174](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L174) · [kautodiff.h:175](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9124310967e14942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_square](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L946)

  **Call shape [`kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L946):**

  ```lm2
  ml\kann\kad_srand(input_d input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1017)

  Source: [kautodiff.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_851fa6042ed5b2f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_srand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L790)

  f(x_1,...,x_n) = [x_1,...,x_n] (stack pooling)

  **Call shape [`kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L790):**

  ```lm2
  ml\kann\kad_stack(input_n input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-242)

  Source: [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d2bdf71a24b82150).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_stack](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1691)

  layer normalization; applied to the last dimension

  **Call shape [`kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1691):**

  ```lm2
  ml\kann\kad_stdnorm(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-123) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_6b5aa5f227feafa6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_stdnorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1777)

  f(x,y) = x - y (generalized element-wise subtraction)

  **Call shape [`kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1777):**

  ```lm2
  ml\kann\kad_sub(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-103) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1bba56aa1b23597c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sub](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L764)

  manually (as a hyperparameter) choose one input, default to 0

  **Call shape [`kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L764):**

  ```lm2
  ml\kann\kad_switch(input_n input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-357)

  Source: [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d11d46cdc06bf60e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L839)

  **Call shape [`kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L839):**

  ```lm2
  ml\kann\kad_sync_dim(input_n input_v input_batch_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-401)

  Source: [kautodiff.h:116](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bbe56b2d98652970).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sync_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1697)

  f(x) = (1-exp(-2x)) / (1+exp(-2x)) (element-wise tanh)

  **Call shape [`kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1697):**

  ```lm2
  ml\kann\kad_tanh(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-119) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_93e5cb805bbdc6a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_tanh](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1560)

  debugging routines

  **Call shape [`kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1560):**

  ```lm2
  ml\kann\kad_trap_fe()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kautodiff.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2362)

  Source: [kautodiff.c:2358](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L2358) · [kautodiff.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_19befc21ee3d9778).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_trap_fe](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)

- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L884)

  Unroll a recurrent computation graph

  **Result:** list of nodes in the unrolled graph

  **Call shape [`kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L884):**

  ```lm2
  ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-793)

  Source: [kautodiff.h:127](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L127) · [kautodiff.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d66a0ee11268cb80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

- [`ml\kad_var`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f)

  define a variable, a constant or a feed (placeholder in TensorFlow)

  **Call form `kad_var`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-59)

  Source: [kautodiff.h:142](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L142) · [kautodiff.h:143](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Call template: `ml\kad_len`

Count 6 elements in a node with shape [2,3].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ml\kann\const_kad_node_t: p
        return: int
        run:
            return: ml\kad_len(p)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `p` | Live kad_node_t with n_d=2 and d[0]=2,d[1]=3, created through the admitted node API or a validated native fixture. |

The check expects the native result: `6`.

[LMX example](../../docs/core_catalog/bindings/kann_kann.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/kann_kann.help.lm2#L63)

Test execution status: `NOT_RUN`.

<a id="family-nn-shape-3"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `x`, `p` | Input node or array of nodes to concatenate. |
| `axis`, `start`, `end` | Selected axis and slice bounds. |
| `n`, `n_d`, `d` | Node/axis count and array of new shape dimensions. |

- [`ml\kad_concat`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e381295b3ef30304)

  concatenate on the axis-th dimension

  **Call form `kad_concat`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-319)

  Source: [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e381295b3ef30304).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_concat](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L692)

  the array version of concat

  **Call shape [`kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L692):**

  ```lm2
  ml\kann\kad_concat_array(input_axis input_n input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-306)

  Source: [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4f0228f3ef56b3f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_concat_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1284)

  reshape; similar behavior to TensorFlow's reshape()

  **Call shape [`kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1284):**

  ```lm2
  ml\kann\kad_reshape(input_x input_n_d input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-333)

  Source: [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4073921fff24b830).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reshape](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1179)

  special operators

  **Call shape [`kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1179):**

  ```lm2
  ml\kann\kad_slice(input_x input_axis input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-293)

  Source: [kautodiff.c:291](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L291) · [kautodiff.h:197](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_dd6ecbf6637bcea5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_slice](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)

<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `x`, `y` — Two matrix nodes; inner product dimensions must agree, and the result is a new graph node.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1756)

  f(x,y) = x * y (general matrix product)

  **Call shape [`kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1756):**

  ```lm2
  ml\kann\kad_matmul(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-106) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_16dff0fed62da5a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_matmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `axis` | Input node and axis for summation or averaging. |
| `n` | For `kad_max`, number of nodes in array `x` over which the maximum is taken. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L783)

  f(x_1,...,x_n) = max{x_1,...,x_n} (max pooling)

  **Call shape [`kad_max`](../../docs/core_catalog/bindings/ml.lm2#L783):**

  ```lm2
  ml\kann\kad_max(input_n input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-241)

  Source: [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_817b4b6b9a439cb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1108)

  tf.reduce_mean(x, axis)

  **Call shape [`kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1108):**

  ```lm2
  ml\kann\kad_reduce_mean(input_x input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-271)

  Source: [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b47aaf864360e49c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reduce_mean](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1115)

  dimension reduction

  **Call shape [`kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1115):**

  ```lm2
  ml\kann\kad_reduce_sum(input_x input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kautodiff.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-270)

  Source: [kautodiff.h:193](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L193) · [kautodiff.h:194](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5fdf576e49f0284d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reduce_sum](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `x` — Input softmax node; normalization uses the last dimension of its shape.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1679)

  f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

  **Call shape [`kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1679):**

  ```lm2
  ml\kann\kad_softmax(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [kautodiff.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-122) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_fb101f6e5bfe5032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_softmax](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

<a id="family-nn-pointwise-6"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Network, cost-node label and whether to compute gradients as well. |
| `x`, `y`, `n` | Input/target arrays containing n examples for network cost evaluation. |
| `g`, `thres` | Array of n gradients and the norm-clipping threshold. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1416)

  Compute the cost and optionally gradients

  **Result:** cost

  **Call shape [`kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1416):**

  ```lm2
  ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-375) · [kann.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-467)

  Source: [kann.h:124](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L124) · [kann.h:133](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1fe190d17f88d382).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1458)

  **Call shape [`kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1458):**

  ```lm2
  ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-949)

  Source: [kann.h:235](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bff9290feda377d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_cost_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L640)

  **Call shape [`kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L640):**

  ```lm2
  ml\kann\kann_grad_clip(input_thres input_n input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

  Source: [kann.h:204](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204) · [kann.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kann/kann.c#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bbe4ad8e3bc846f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_grad_clip](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204)

<a id="family-layer-3"></a>
### Layers and model execution

**Arguments:** `t`, `n_out`, `cost_type` — Output-layer input node, output width and loss-function type.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1162)

  **Call shape [`kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1162):**

  ```lm2
  ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-763)

  Source: [kann.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b375eb2557b3da84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `ann`, `config` | Network/configuration for settings and property queries. |
| `ext_flag`, `ext_label` | Role flags and external-node label for locating graph inputs/outputs. |
| `src`, `des`, `size`, `base` | Copy source/destination and size; `base` is the storage region base. |
| `n_threads`, `max_batch_size` | Execution thread count and maximum batch size. |
| `h0`, `h`, `decay`, `g` | Previous state/accumulator, decay coefficient and gradients in training helpers. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6242)

  padding, cropping, upsample

  **Call shape [`UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6242):**

  ```lm2
  ml\nnom\UpSample(input_kernel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_upsample.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-31)

  Source: [nnom_upsample.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L30) · [nnom_layers.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_26eaaf041b5be505).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L431)

  Sets weights randomly. Called by init.

  **Call shape [`genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L431):**

  ```lm2
  ml\genann\genann_randomize(input_ann)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [genann.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-197)

  Source: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2b9e20c496f495a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_randomize](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L662)

  RMSprop update

  **Call shape [`kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L662):**

  ```lm2
  ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-802) · [kann.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-826)

  Source: [kann.c:795](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L795) · [kann.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_08c8ddbefc4d01b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_RMSprop](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)

- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1470)

  **Call shape [`kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1470):**

  ```lm2
  ml\kann\kann_apply1(input_a input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-989)

  Source: [kann.h:237](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b195ba9b508e75b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_apply1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1486)

  **Call shape [`kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1486):**

  ```lm2
  ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-978)

  Source: [kann.h:236](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e213f6a3d82e06a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_apply1_to](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L958)

  **Call shape [`kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L958):**

  ```lm2
  ml\kann\kann_class_error(input_ann input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-442) · [kann.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-469)

  Source: [kann.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_20ff420784bebd54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_class_error](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L974)

  Get the size of a feed node, assuming mini-batch size 1

  **Result:** size>=0; -1 if not found; -2 if found multiple

  **Call shape [`kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L974):**

  ```lm2
  ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-172)

  Source: [kann.h:162](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L162) · [kann.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_52b5d97be6564da2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_feed_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L983)

  Find a node

  **Result:** >=0 if found; -1 if not found; -2 if found multiple

  **Call shape [`kann_find`](../../docs/core_catalog/bindings/ml.lm2#L983):**

  ```lm2
  ml\kann\kann_find(input_a input_ext_flag input_ext_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-153)

  Source: [kann.h:151](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L151) · [kann.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_983d53368a84e5ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_find](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1442)

  Enable/disable multi-threading (requiring pthread)

  **Call shape [`kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1442):**

  ```lm2
  ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-319) · [kann.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-466)

  Source: [kann.h:99](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L99) · [kann.h:110](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1745e1d1b7d64741).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L703)

  **Call shape [`kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L703):**

  ```lm2
  ml\kann\kann_shuffle(input_n input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-785)

  Source: [kann.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_3889aab2e4cf754a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_shuffle](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1400)

  Switch between training and prediction networks (effective only when there are switch nodes)

  **Call shape [`kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1400):**

  ```lm2
  ml\kann\kann_switch(input_a input_is_train)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [kann.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-454) · [kann.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-470)

  Source: [kann.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L182) · [kann.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_13efd091c3c24235).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

- [`ml\kann_unroll`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227)

  Unroll an RNN

  **Result:** an unrolled network, or NULL if the network is not an RNN

  **Call form `kann_unroll`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-113)

  Source: [kann.h:84](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L84) · [kann.h:92](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1498)

  **Call shape [`kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1498):**

  ```lm2
  ml\kann\kann_unroll_array(input_a input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-104)

  Source: [kann.h:94](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_80de6ae90386b4fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_unroll_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112)

  q15 shift to q7

  **Call shape [`local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112):**

  ```lm2
  ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1680)

  Source: [nnom_local.c:1679](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1679) · [nnom_local.h:883](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_af565c87001dd118).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q15_to_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L884)

- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5604)

  **Call shape [`local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5604):**

  ```lm2
  ml\nnom\local_q7_to_q15(input_src input_des input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1659)

  Source: [nnom_local.h:881](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_909686fa87dd70c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q7_to_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5612)

  Convert Q7 to Q15

  **Call shape [`local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5612):**

  ```lm2
  ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_local.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1639)

  Source: [nnom_local.h:879](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L879) · [nnom_local.h:880](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6a90022faed36907).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q7_to_q15_no_shift](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)

- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L6125)

  utils

  **Call shape [`nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L6125):**

  ```lm2
  ml\nnom\nnom_alignto(input_value input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-90)

  Source: [nnom.h:379](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L379) · [nnom.h:380](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b0bda159d97e663a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_alignto](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)

- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6774)

  return the length of the hook lists

  **Call shape [`nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6774):**

  ```lm2
  ml\nnom\nnom_hook_length(input_hook)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-471)

  Source: [nnom.c:470](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L470) · [nnom.h:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_eccb218bda9e84a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_hook_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)

- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6785)

  return the length of the io lists

  **Call shape [`nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6785):**

  ```lm2
  ml\nnom\nnom_io_length(input_io)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-457)

  Source: [nnom.c:456](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L456) · [nnom.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a49946b58b65c95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_io_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)

- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4616)

  local static functions when libc is not available

  **Call shape [`nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4616):**

  ```lm2
  ml\nnom\nnom_set_static_buf(input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-30)

  Source: [nnom.h:333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L333) · [nnom.h:335](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6f2c772ed5a15183).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_set_static_buf](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)

- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7174)

  the state buffer and computational buffer shape of the cell

  **Call shape [`simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7174):**

  ```lm2
  ml\nnom\simple_cell_build(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_simple_cell.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-63)

  Source: [nnom_simple_cell.c:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L62) · [nnom_simple_cell.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7fcc9a41c9868f98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6699)

  RNN cells The shape for RNN input is (batch, timestamp, feature), where batch is always 1.

  **Call shape [`simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6699):**

  ```lm2
  ml\nnom\simple_cell_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_simple_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-30)

  Source: [nnom_simple_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L27) · [nnom_simple_cell.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a159e879889e6ce9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7027)

  Methods

  **Call shape [`upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7027):**

  ```lm2
  ml\nnom\upsample_build(input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_upsample.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-64)

  Source: [nnom_upsample.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L46) · [nnom_upsample.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1046bf3cd132517e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6721)

  API

  **Call shape [`upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6721):**

  ```lm2
  ml\nnom\upsample_s(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nnom_upsample.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-22)

  Source: [nnom_upsample.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L42) · [nnom_upsample.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c07555b84e2f3e15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7720)

  **Call shape [`xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7720):**

  ```lm2
  ml\tinn\xtbuild(input_nips input_nhid input_nops)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-112)

  Source: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_dc5efa89fe030619).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtbuild](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7771)

  Prints an array of floats. Useful for printing predictions.

  **Call shape [`xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7771):**

  ```lm2
  ml\tinn\xtprint(input_arr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Tinn.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-170)

  Source: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_6e5e534ece637e10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtprint](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

[All operator groups](../operators.en.md)
