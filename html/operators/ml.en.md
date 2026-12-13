# Machine learning

Machine learning — the Genann, KANN, Neural Network (afan0918), NNoM and Tinn libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml`.

Working with a model involves preparing data and network structure, running a forward calculation, and, for training, computing loss and updating parameters. Tensor shapes, value types and intermediate storage follow the particular model.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Genann | [Help](../../docs/core_catalog/bindings/genann_genann.help.lm2) · [Example](../../docs/core_catalog/bindings/help/genann_genann.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L282) | genann implements small fully connected neural networks with selectable activation callbacks. |
| KANN | [Help](../../docs/core_catalog/bindings/kann_kann.help.lm2) · [Example](../../docs/core_catalog/bindings/help/kann_kann.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L463) | Build computational graphs for neural networks and automatic differentiation with explicit node dimensions. |
| Neural Network (afan0918) | [Help](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2) · [Example](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L10) | Build and train dense neural networks; the scalar error helper computes half the squared output difference. |
| Tinn | [Help](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2) · [Example](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L7644) | Train a one-hidden-layer neural network whose Tinn struct contains pointers to mutable weights and activation buffers. |
| NNoM | [Help](../../docs/core_catalog/bindings/nnom_nnom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/nnom_nnom.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L3977) | Small neural-network inference for embedded systems. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Linear activation through a named signature

An activation function turns a neuron’s input into its output. Genann’s linear activation passes the value through unchanged. Give this function a local name, `linear`, with a signature specifying its input and result types.

```lm2
GenannLinearExample:
    @ml\genann\const_genann: ann
    double: a
    return: double
    run:
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear ml\genann\genann_act_linear
        return: linear(ann := ann, a := a)
```

For input `a` equal to 3.25, the result is 3.25. The `@` in the type of `ann` specifies a pointer to an existing network. The declarations come from `bindings/ml.lm2` and `signatures/components/genann_genann.lmx`.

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

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4283)

  (deprecated) change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4283):**

  ```lm2
  ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
  ```

  **C implementation:** [nnom_tensor.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-228)

  Source: [nnom_tensor.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-225) · [nnom_tensor.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-48) · [LMX adapter: ml.lm2:4275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4275)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_53abb74e81bf1a55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L435)

  Returns a new copy of ann.

  **Call shape [`genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L435):**

  ```lm2
  ml\genann\genann_copy(input_ann)
  ```

  **C implementation:** [genann.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-181)

  Source: [genann.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-82) · [LMX adapter: ml.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429) · [genann.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-83) · [LMX adapter: ml.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2abeb2ab6b304ac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:83 (genann: genann_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-83) · [LMX adapter: ml.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429)

  <a id="scenario-genann-independent-copy"></a>
  **An independent network copy**

  A network with no hidden layers computes y=2x+1. Select linear activation, input weight 2, and bias weight −1, because genann multiplies that weight by −1. Copy the network and change only the copy’s input weight to 3. Evaluate both at x=3.

  ```lm3
  include: "../bindings/ml.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/genann.lm2"

  GenannIndependentCopy:
      return: int
      run:
          @ml\genann\genann: original := ml\genann_init(1 0 0 1)
          Standard\assert(original != 0)
          GenannNative\useLinearOutput(original)
          original\weight[0] := -1.0
          original\weight[1] := 2.0
          @ml\genann\genann: copied := ml\genann_copy(original)
          Standard\assert(copied != 0)
          Standard\assert(copied\weight != original\weight)
          copied\weight[1] := 3.0
          [1]double: input := [3.0]
          const: @double: originalResult := ml\genann_run(original @input[0])
          double: first := originalResult[0]
          const: @double: copiedResult := ml\genann_run(copied @input[0])
          double: second := copiedResult[0]
          Standard\assert(first = 7.0)
          Standard\assert(second = 10.0)
          Standard\assert(original\weight[1] = 2.0)
          ml\genann_free(copied)
          ml\genann_free(original)
          Standard\puts("original = 7; independent copy = 10")
          return: 0
  ```

  The original returns 7 and the copy returns 10. Modifying the copy leaves the original weights unchanged; free the two networks separately.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.lm3&lang=en&ref=main#line-1)

- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L306)

  Creates and returns a new ann.

  **Call shape [`genann_init`](../../docs/core_catalog/bindings/ml.lm2#L306):**

  ```lm2
  ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
  ```

  **C implementation:** [genann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-104)

  Source: [genann.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-73) · [LMX adapter: ml.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297) · [genann.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-74) · [LMX adapter: ml.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_43af6dcbdac5233e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:74 (genann: genann_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-74) · [LMX adapter: ml.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297)

- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4291)

  deprecated.

  **Call shape [`hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4291):**

  ```lm2
  ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  (deprecated by tensor_hwc2chw version)
  change format from CHW to HWC
  the shape of the data, input data, output data

  </details>

  **C implementation:** [nnom_tensor.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-210)

  Source: [nnom_tensor.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-207) · [nnom_tensor.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-46) · [LMX adapter: ml.lm2:4275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4275)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2509e8fcef52db6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1348)

  **Call shape [`kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1348):**

  ```lm2
  ml\kann\kann_clone(input_a input_batch_size)
  ```

  **C implementation:** [kann.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-94)

  Source: [kann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-95) · [LMX adapter: ml.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8fb2804d47c5dcac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:95 (kann: kann_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-95) · [LMX adapter: ml.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1340)

- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1386)

  Copy internal values back to a node

  **Call shape [`kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1386):**

  ```lm2
  ml\kann\kann_copy_mt(input_a input_mbs input_i)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In the multi-threading mode, node values are stored in kann_t::mt but not in
  each node. This function copies values back to a specified node.

  </details>

  **C implementation:** [kann.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-409)

  Source: [kann.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-139) · [LMX adapter: ml.lm2:1378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378) · [kann.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-149) · [LMX adapter: ml.lm2:1378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_82c432d9de452161).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:149 (kann: kann_copy_mt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-149) · [LMX adapter: ml.lm2:1378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378)

- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1484)

  Bind float arrays to feed nodes

  **Result:** number of matching feed nodes

  **Call shape [`kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1484):**

  ```lm2
  ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
  ```

  **C implementation:** [kann.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-162)

  Source: [kann.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-112) · [LMX adapter: ml.lm2:1471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471) · [kann.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-122) · [LMX adapter: ml.lm2:1471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_643c4425eaf59884).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:122 (kann: kann_feed_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-122) · [LMX adapter: ml.lm2:1471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471)

- [`ml\kann_new`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61)

  Generate a network from a computational graph

  **Result:** network on success, or NULL otherwise

  **Call form `kann_new`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  A network must have at least one scalar cost node (i.e. whose n_d==0). It
  may optionally contain other cost nodes or output nodes not leading to the
  primary cost node.

  ...     other nodes (of type kad_node_t*) without predecessors

  </details>

  **C implementation:** [kann.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-59)

  Source: [kann.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-69) · [LMX description: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165) · [kann.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-82) · [LMX description: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:82 (kann: kann_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-82) · [LMX description: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165)

- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L533)

  **Call shape [`kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L533):**

  ```lm2
  ml\kann\kann_new_bias(input_n)
  ```

  **C implementation:** [kann.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-671)

  Source: [kann.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-221) · [LMX adapter: ml.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-528)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7c10c6d99eb153dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:221 (kann: kann_new_bias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-221) · [LMX adapter: ml.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-528)

- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d)

  flag can be KAD_CONST or KAD_VAR

  **Call form `kann_new_leaf`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-660)

  Source: [kann.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-218) · [LMX description: kann_kann.lmx:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-167)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:218 (kann: kann_new_leaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-218) · [LMX description: kann_kann.lmx:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-167)

- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336)

  **Call form `kann_new_leaf2`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-560)

  Source: [kann.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-225) · [LMX description: kann_kann.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:225 (kann: kann_new_leaf2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-225) · [LMX description: kann_kann.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-168)

- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1496)

  **Call shape [`kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1496):**

  ```lm2
  ml\kann\kann_new_scalar(input_flag input_x)
  ```

  **C implementation:** [kann.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-668)

  Source: [kann.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-219) · [LMX adapter: ml.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1489)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d3c75130d9276bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:219 (kann: kann_new_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-219) · [LMX adapter: ml.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1489)

- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L524)

  **Call shape [`kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L524):**

  ```lm2
  ml\kann\kann_new_weight(input_n_row input_n_col)
  ```

  **C implementation:** [kann.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-669)

  Source: [kann.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-220) · [LMX adapter: ml.lm2:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-518)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_14cc94c50803edbc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:220 (kann: kann_new_weight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-220) · [LMX adapter: ml.lm2:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-518)

- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4318)

  initialise/create new tensor

  **Call shape [`new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4318):**

  ```lm2
  ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
  ```

  **C implementation:** [nnom_tensor.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-53)

  Source: [nnom_tensor.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-52) · [nnom_tensor.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-25) · [LMX adapter: ml.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4309)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a64702b7b31e4b9e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7222)

  memory (malloc + memeset 0)

  **Call shape [`nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7222):**

  ```lm2
  ml\nnom\nnom_mem(input_size)
  ```

  **C implementation:** [nnom.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-58)

  Source: [nnom.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-384) · [LMX adapter: ml.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7211) · [nnom.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-385) · [LMX adapter: ml.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7211)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3074294852097c20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:385 (nnom: nnom_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-385) · [LMX adapter: ml.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7211)

- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6368)

  get how much memory has been taken

  **Call shape [`nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6368):**

  ```lm2
  ml\nnom\nnom_mem_stat()
  ```

  **C implementation:** [nnom.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-70)

  Source: [nnom.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-387) · [LMX adapter: ml.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6362) · [nnom.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-388) · [LMX adapter: ml.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6362)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_efba9a4bb5a511cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:388 (nnom: nnom_mem_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-388) · [LMX adapter: ml.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6362)

- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7137)

  change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7137):**

  ```lm2
  ml\nnom\tensor_chw2hwc_q7(input_des input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  only support 3d tensor
  change format from CHW to HWC

  </details>

  **C implementation:** [nnom_tensor.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-183)

  Source: [nnom_tensor.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-181) · [nnom_tensor.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-42) · [LMX adapter: ml.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7131)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab0516d24f265c71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7127)

  this method copy the attributes of a tensor to a new tensor before that, src and des tensor must already have QTYPE and NUM_OF_DIM set. Note, the tensors must have the same lenght. this method wont cpy the memory pointer data (we will assign memory later after building)

  **Call shape [`tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7127):**

  ```lm2
  ml\nnom\tensor_cpy_attr(input_des input_src)
  ```

  **C implementation:** [nnom_tensor.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-137)

  Source: [nnom_tensor.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-134) · [nnom_tensor.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-32) · [LMX adapter: ml.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7118)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b0639746a6f726cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7153)

  **Call shape [`tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7153):**

  ```lm2
  ml\nnom\tensor_get_num_channel(input_t)
  ```

  **C implementation:** [nnom_tensor.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-39)

  Source: [nnom_tensor.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-33) · [LMX adapter: ml.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7148)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fb33e38e53a95107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7144)

  only support 3d tensor change format from CHW to HWC the shape of the data, input data, output data

  **Call shape [`tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7144):**

  ```lm2
  ml\nnom\tensor_hwc2chw_q7(input_des input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  change format from CHW to HWC
  the shape of the data, input data, output data

  </details>

  **C implementation:** [nnom_tensor.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-162)

  Source: [nnom_tensor.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-160) · [nnom_tensor.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-37) · [LMX adapter: ml.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7131)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3c3cc09a99052b75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5399)

  set tensor by pointer for tensor with quantized type NNOM_QTYPE_PER_AXIS

  **Call shape [`tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5399):**

  ```lm2
  ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **C implementation:** [nnom_tensor.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-111)

  Source: [nnom_tensor.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-109) · [nnom_tensor.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-30) · [LMX adapter: ml.lm2:5384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5384)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4038f098f9a3f9d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5379)

  set tensor by value for tensor with quantized type NNOM_QTYPE_PER_TENSOR

  **Call shape [`tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5379):**

  ```lm2
  ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **C implementation:** [nnom_tensor.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-93)

  Source: [nnom_tensor.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-91) · [nnom_tensor.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-26) · [LMX adapter: ml.lm2:5364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5364)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_de13283095be87dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7159)

  tensor size

  **Call shape [`tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7159):**

  ```lm2
  ml\nnom\tensor_size(input_t)
  ```

  <a id="worked-capi_5cf3220627d37216"></a>
  **LMX example · `tensor_size`**

  Compare the result of `tensor_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := ml\nnom\tensor_size(t)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [nnom_tensor.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-22)

  Source: [nnom_tensor.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-21) · [nnom_tensor.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-34) · [LMX adapter: ml.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7148)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5cf3220627d37216).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7164)

  **Call shape [`tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7164):**

  ```lm2
  ml\nnom\tensor_size_byte(input_t)
  ```

  **C implementation:** [nnom_tensor.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-33)

  Source: [nnom_tensor.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-35) · [LMX adapter: ml.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7148)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_79ed823b5f4e47dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate"></a>
### Storage preparation and release

| Arguments | Meaning and use |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Tensor, network, data set or RNN cell whose resources are released. |
| `p`, `size` | Block to free or new allocation size in bytes. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7172)

  **Call shape [`delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7172):**

  ```lm2
  ml\nnom\delete_tensor(input_t)
  ```

  **C implementation:** [nnom_tensor.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-85)

  Source: [nnom_tensor.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-24) · [LMX adapter: ml.lm2:7168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7168)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f90f53dae7d87561).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L418)

  Frees the memory used by an ann.

  **Call shape [`genann_free`](../../docs/core_catalog/bindings/ml.lm2#L418):**

  ```lm2
  ml\genann\genann_free(input_ann)
  ```

  <a id="worked-capi_beec36282fb8680b"></a>
  **LMX example · `genann_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ml\genann\genann_free(ann)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `genann_free`.

  **C implementation:** [genann.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-207)

  Source: [genann.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-85) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413) · [genann.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-86) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_beec36282fb8680b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:86 (genann: genann_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-86) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1736)

  **Call shape [`kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1736):**

  ```lm2
  ml\kann\kann_data_free(input_d)
  ```

  **C implementation:** [kann_data.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-100)

  Source: [kann_data.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-16) · [LMX adapter: ml.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1732)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_95ad82ede1496f22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann_data.h:16 (kann: kann_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-16) · [LMX adapter: ml.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1732)

- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1755)

  delete a network generated by kann_new() or kann_layer_final()

  **Call shape [`kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1755):**

  ```lm2
  ml\kann\kann_delete(input_a)
  ```

  **C implementation:** [kann.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-135)

  Source: [kann.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-96) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7b2e99f701e84da9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:96 (kann: kann_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-96) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1761)

  delete a network generated by kann_unroll()

  **Call shape [`kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1761):**

  ```lm2
  ml\kann\kann_delete_unrolled(input_a)
  ```

  **C implementation:** [kann.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-128)

  Source: [kann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-97) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_60df097b606fae6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:97 (kann: kann_delete_unrolled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-97) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6401)

  **Call shape [`nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6401):**

  ```lm2
  ml\nnom\nnom_free(input_p)
  ```

  **C implementation:** [nnom.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-55)

  Source: [nnom.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-337) · [LMX adapter: ml.lm2:6397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6397)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0f1704c0b0e1a48c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:337 (nnom: nnom_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-337) · [LMX adapter: ml.lm2:6397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6397)

- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7216)

  **Call shape [`nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7216):**

  ```lm2
  ml\nnom\nnom_malloc(input_size)
  ```

  **C implementation:** [nnom.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-36)

  Source: [nnom.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-336) · [LMX adapter: ml.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7211)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cf61a397c316f11c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:336 (nnom: nnom_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-336) · [LMX adapter: ml.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7211)

- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7107)

  **Call shape [`simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7107):**

  ```lm2
  ml\nnom\simple_cell_free(input_cell)
  ```

  **C implementation:** [nnom_simple_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-57)

  Source: [nnom_simple_cell.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-77) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b71ac992b3b2e8f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7663)

  **Call shape [`xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7663):**

  ```lm2
  ml\tinn\xtfree(input_arg1)
  ```

  **C implementation:** [Tinn.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-161)

  Source: [Tinn.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-38) · [LMX adapter: ml.lm2:7659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7659)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_d55539903135f7aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:38 (tinn: xtfree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-38) · [LMX adapter: ml.lm2:7659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7659)

<a id="family-data"></a>
### Data and serialization

| Arguments | Meaning and use |
| --- | --- |
| `ann` | Network to save; loading returns a newly created network. |
| `fn`, `path`, `fp`, `in`, `out` | Filename or open stream for reading/writing a model or data. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L399)

  Creates ANN from file saved with genann_write.

  **Call shape [`genann_read`](../../docs/core_catalog/bindings/ml.lm2#L399):**

  ```lm2
  ml\genann\genann_read(input_in)
  ```

  <a id="worked-capi_1065de2c0e707572"></a>
  **LMX example · `genann_read`**

  Save the address returned by `genann_read` and check it before accessing the data.

  ```lm2
  @ml\genann\genann: address := ml\genann\genann_read(in)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [genann.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-151)

  Source: [genann.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-76) · [LMX adapter: ml.lm2:393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393) · [genann.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-77) · [LMX adapter: ml.lm2:393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_1065de2c0e707572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:77 (genann: genann_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-77) · [LMX adapter: ml.lm2:393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393)

- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L388)

  Saves the ann.

  **Call shape [`genann_write`](../../docs/core_catalog/bindings/ml.lm2#L388):**

  ```lm2
  ml\genann\genann_write(input_ann input_out)
  ```

  **C implementation:** [genann.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-408)

  Source: [genann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-94) · [LMX adapter: ml.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381) · [genann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-95) · [LMX adapter: ml.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_00abdf2bd40c96b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:95 (genann: genann_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-95) · [LMX adapter: ml.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381)

- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L471)

  **Call shape [`kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L471):**

  ```lm2
  ml\kann\kann_data_read(input_fn)
  ```

  **C implementation:** [kann_data.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-15)

  Source: [kann_data.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-15) · [LMX adapter: ml.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_415712e1bf7c85a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann_data.h:15 (kann: kann_data_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-15) · [LMX adapter: ml.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-466)

- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L480)

  **Call shape [`kann_load`](../../docs/core_catalog/bindings/ml.lm2#L480):**

  ```lm2
  ml\kann\kann_load(input_fn)
  ```

  **C implementation:** [kann.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-520)

  Source: [kann.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-243) · [LMX adapter: ml.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-475)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5d66343a2574c3a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:243 (kann: kann_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-243) · [LMX adapter: ml.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-475)

- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1548)

  **Call shape [`kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1548):**

  ```lm2
  ml\kann\kann_load_fp(input_fp)
  ```

  **C implementation:** [kann.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-496)

  Source: [kann.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-242) · [LMX adapter: ml.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1543)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_faf96c02ae22a93f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:242 (kann: kann_load_fp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-242) · [LMX adapter: ml.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1543)

- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L604)

  **Call shape [`kann_save`](../../docs/core_catalog/bindings/ml.lm2#L604):**

  ```lm2
  ml\kann\kann_save(input_fn input_ann)
  ```

  **C implementation:** [kann.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-488)

  Source: [kann.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-241) · [LMX adapter: ml.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-598)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a1e473139a105e9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:241 (kann: kann_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-241) · [LMX adapter: ml.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-598)

- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L912)

  model I/O

  **Call shape [`kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L912):**

  ```lm2
  ml\kann\kann_save_fp(input_fp input_ann)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ********************
  ** @@IO: model I/O ***
  *********************

  </details>

  **C implementation:** [kann.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-479)

  Source: [kann.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-473) · [kann.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-239) · [LMX adapter: ml.lm2:905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e91d8b60c0874fc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:240 (kann: kann_save_fp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-240) · [LMX adapter: ml.lm2:905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-905)

- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L7673)

  **Call shape [`xtload`](../../docs/core_catalog/bindings/ml.lm2#L7673):**

  ```lm2
  ml\tinn\xtload(input_path)
  ```

  **C implementation:** [Tinn.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-143)

  Source: [Tinn.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-36) · [LMX adapter: ml.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7668)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_eca9a9b4dece9642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:36 (tinn: xtload)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-36) · [LMX adapter: ml.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7668)

- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7696)

  **Call shape [`xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7696):**

  ```lm2
  ml\tinn\xtsave(input_arg1 input_path)
  ```

  **C implementation:** [Tinn.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-131)

  Source: [Tinn.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-34) · [LMX adapter: ml.lm2:7690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7690)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_9fbc28e9544b86e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:34 (tinn: xtsave)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-34) · [LMX adapter: ml.lm2:7690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7690)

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

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L4122)

  concate method concate requires more than one input module. aux input will be allocated in model.merge()

  **Call shape [`Concat`](../../docs/core_catalog/bindings/ml.lm2#L4122):**

  ```lm2
  ml\nnom\Concat(input_axis)
  ```

  <a id="worked-capi_cd38bc96115c1273"></a>
  **LMX example · `Concat`**

  Save the address returned by `Concat` and check it before accessing the data.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\Concat(axis)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [nnom_concat.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-32)

  Source: [nnom_concat.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-30) · [nnom_concat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-48) · [LMX adapter: ml.lm2:4116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4116)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cd38bc96115c1273).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L5933)

  Cropping layer

  **Call shape [`Cropping`](../../docs/core_catalog/bindings/ml.lm2#L5933):**

  ```lm2
  ml\nnom\Cropping(input_pad)
  ```

  **C implementation:** [nnom_cropping.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-31)

  Source: [nnom_cropping.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-30) · [nnom_cropping.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-42) · [LMX adapter: ml.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5927)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_774afaf17e7441c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6334)

  **Call shape [`Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6334):**

  ```lm2
  ml\nnom\Flatten()
  ```

  **C implementation:** [nnom_flatten.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-30)

  Source: [nnom_flatten.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-40) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_51337c7719d132d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L5939)

  Zero padding layer

  **Call shape [`ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L5939):**

  ```lm2
  ml\nnom\ZeroPadding(input_pad)
  ```

  **C implementation:** [nnom_zero_padding.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-31)

  Source: [nnom_zero_padding.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-30) · [nnom_zero_padding.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-44) · [LMX adapter: ml.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5927)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_40274caf359f8e2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6758)

  method

  **Call shape [`concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6758):**

  ```lm2
  ml\nnom\concat_build(input_layer)
  ```

  **C implementation:** [nnom_concat.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-66)

  Source: [nnom_concat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-42) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_concat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-43) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4e8eafbeb45ef2ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6763)

  **Call shape [`concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6763):**

  ```lm2
  ml\nnom\concat_run(input_layer)
  ```

  **C implementation:** [nnom_concat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-149)

  Source: [nnom_concat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-44) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3577cf86ce9b28dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6412)

  API

  **Call shape [`concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6412):**

  ```lm2
  ml\nnom\concat_s(input_config)
  ```

  **C implementation:** [nnom_concat.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-22)

  Source: [nnom_concat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-46) · [LMX adapter: ml.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6406) · [nnom_concat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-47) · [LMX adapter: ml.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6406)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ad8643fc0145c62b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6796)

  method

  **Call shape [`cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6796):**

  ```lm2
  ml\nnom\cropping_build(input_layer)
  ```

  **C implementation:** [nnom_cropping.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-45)

  Source: [nnom_cropping.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_cropping.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-37) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_15131f2ec5ae3064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6801)

  **Call shape [`cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6801):**

  ```lm2
  ml\nnom\cropping_run(input_layer)
  ```

  **C implementation:** [nnom_cropping.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-69)

  Source: [nnom_cropping.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-38) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b65e910468dec551).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6450)

  API

  **Call shape [`cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6450):**

  ```lm2
  ml\nnom\cropping_s(input_config)
  ```

  **C implementation:** [nnom_cropping.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-22)

  Source: [nnom_cropping.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-40) · [LMX adapter: ml.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6443) · [nnom_cropping.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-41) · [LMX adapter: ml.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6443)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab820ce61400cb08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6846)

  method

  **Call shape [`flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6846):**

  ```lm2
  ml\nnom\flatten_build(input_layer)
  ```

  **C implementation:** [nnom_flatten.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-63)

  Source: [nnom_flatten.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-34) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_flatten.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-35) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ec8152a0fb950fe3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6851)

  **Call shape [`flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6851):**

  ```lm2
  ml\nnom\flatten_run(input_layer)
  ```

  **C implementation:** [nnom_flatten.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-77)

  Source: [nnom_flatten.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_18270a31582363bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6473)

  API

  **Call shape [`flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6473):**

  ```lm2
  ml\nnom\flatten_s(input_config)
  ```

  **C implementation:** [nnom_flatten.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-22)

  Source: [nnom_flatten.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-38) · [LMX adapter: ml.lm2:6466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6466) · [nnom_flatten.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-39) · [LMX adapter: ml.lm2:6466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6466)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8fd626948dd258df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4535)

  **Call shape [`local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4535):**

  ```lm2
  ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local_q15.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-985)

  Source: [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518) · [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5567691e640b7c7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:800 (nnom: local_cropping_CHW_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4985)

  **Call shape [`local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4985):**

  ```lm2
  ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-985)

  Source: [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968) · [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_662a5b23e56c19ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:341 (nnom: local_cropping_CHW_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4550)

  **Call shape [`local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4550):**

  ```lm2
  ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local_q15.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-952)

  Source: [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518) · [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_766c3d1b6c398061).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:788 (nnom: local_cropping_HWC_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5000)

  **Call shape [`local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5000):**

  ```lm2
  ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-952)

  Source: [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968) · [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a69114c43f0fb0a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:329 (nnom: local_cropping_HWC_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4565)

  **Call shape [`local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4565):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local_q15.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-909)

  Source: [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518) · [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e5f9854b4ca84c6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:776 (nnom: local_zero_padding_CHW_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5015)

  **Call shape [`local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5015):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-908)

  Source: [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968) · [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4c50973bce36f336).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:317 (nnom: local_zero_padding_CHW_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4580)

  **Call shape [`local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4580):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local_q15.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-869)

  Source: [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518) · [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_443afb356b10bdfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:764 (nnom: local_zero_padding_HWC_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4518)

- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5030)

  **Call shape [`local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5030):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **C implementation:** [nnom_local.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-868)

  Source: [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968) · [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_630f6b16dab37e85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:305 (nnom: local_zero_padding_HWC_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:4968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4968)

- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6895)

  **Call shape [`reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6895):**

  ```lm2
  ml\nnom\reshape_build(input_layer)
  ```

  **C implementation:** [nnom_reshape.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-59)

  Source: [nnom_reshape.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-46) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_520f62a5e1aca955).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_free`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a)

  **Call form `reshape_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_reshape.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-47) · [LMX description: nnom_nnom.lmx:289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6901)

  method

  **Call shape [`reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6901):**

  ```lm2
  ml\nnom\reshape_run(input_layer)
  ```

  **C implementation:** [nnom_reshape.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-73)

  Source: [nnom_reshape.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-44) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_reshape.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-45) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ee4259afcffc6d5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6605)

  API

  **Call shape [`reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6605):**

  ```lm2
  ml\nnom\reshape_s(input_config)
  ```

  **C implementation:** [nnom_reshape.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-23)

  Source: [nnom_reshape.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-49) · [LMX adapter: ml.lm2:6598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6598) · [nnom_reshape.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-50) · [LMX adapter: ml.lm2:6598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6598)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_be97084b8b6e6f7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L6962)

  method

  **Call shape [`zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L6962):**

  ```lm2
  ml\nnom\zero_padding_build(input_layer)
  ```

  **C implementation:** [nnom_zero_padding.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-64)

  Source: [nnom_zero_padding.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-46) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_zero_padding.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-47) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d461d5fe332ab85e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L6967)

  **Call shape [`zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L6967):**

  ```lm2
  ml\nnom\zero_padding_run(input_layer)
  ```

  **C implementation:** [nnom_zero_padding.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-87)

  Source: [nnom_zero_padding.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-48) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_aef3c1c3d0d1164b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6653)

  API

  **Call shape [`zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6653):**

  ```lm2
  ml\nnom\zeropadding_s(input_config)
  ```

  **C implementation:** [nnom_zero_padding.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-22)

  Source: [nnom_zero_padding.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-42) · [LMX adapter: ml.lm2:6646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6646) · [nnom_zero_padding.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-43) · [LMX adapter: ml.lm2:6646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6646)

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

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4453)

  **Call shape [`local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4453):**

  ```lm2
  ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-386)

  Source: [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436) · [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5175b80c9264e0ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:632 (nnom: local_up_sampling_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436)

- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4468)

  **Call shape [`local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4468):**

  ```lm2
  ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-354)

  Source: [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436) · [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cf06dbd33f931166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:621 (nnom: local_up_sampling_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4436)

- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4947)

  **Call shape [`local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4947):**

  ```lm2
  ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-387)

  Source: [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931) · [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b8aac59256ded00d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:172 (nnom: local_up_sampling_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931)

- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4963)

  customised up sample pooling

  **Call shape [`local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4963):**

  ```lm2
  ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  <a id="worked-capi_681bd15372495969"></a>
  **LMX example · `local_up_sampling_q7_HWC`**

  Count calls to `local_up_sampling_q7_HWC` while processing the next item.

  ```lm2
  if: hasItem
      ml\nnom\local_up_sampling_q7_HWC(Im_in dim_im_in_x dim_im_in_y ch_im_in dim_kernel_x dim_kernel_y dim_im_out_x dim_im_out_y bufferA Im_out)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [nnom_local.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-355)

  Source: [nnom_local.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-160) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931) · [nnom_local.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-161) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_681bd15372495969).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:161 (nnom: local_up_sampling_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-161) · [LMX adapter: ml.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4931)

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

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L4062)

  **Call shape [`Add`](../../docs/core_catalog/bindings/ml.lm2#L4062):**

  ```lm2
  ml\nnom\Add(input_oshift)
  ```

  **C implementation:** [nnom_matrix.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-54)

  Source: [nnom_matrix.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-55) · [LMX adapter: ml.lm2:4057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4057)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bd3ce125abd069a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L4067)

  **Call shape [`Mult`](../../docs/core_catalog/bindings/ml.lm2#L4067):**

  ```lm2
  ml\nnom\Mult(input_oshift)
  ```

  **C implementation:** [nnom_matrix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-78)

  Source: [nnom_matrix.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-57) · [LMX adapter: ml.lm2:4057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4057)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_74ff5ca3067b0c2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L4072)

  **Call shape [`Sub`](../../docs/core_catalog/bindings/ml.lm2#L4072):**

  ```lm2
  ml\nnom\Sub(input_oshift)
  ```

  **C implementation:** [nnom_matrix.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-66)

  Source: [nnom_matrix.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-56) · [LMX adapter: ml.lm2:4057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4057)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_462830a70a9a29d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L6742)

  **Call shape [`add_run`](../../docs/core_catalog/bindings/ml.lm2#L6742):**

  ```lm2
  ml\nnom\add_run(input_layer)
  ```

  **C implementation:** [nnom_matrix.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-145)

  Source: [nnom_matrix.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-47) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cd9e5d4fa18598d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L6560)

  API

  **Call shape [`add_s`](../../docs/core_catalog/bindings/ml.lm2#L6560):**

  ```lm2
  ml\nnom\add_s(input_config)
  ```

  <a id="worked-capi_198fe1634901afc1"></a>
  **LMX example · `add_s`**

  Save the address returned by `add_s` and check it before accessing the data.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\add_s(config)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [nnom_matrix.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-30)

  Source: [nnom_matrix.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-51) · [LMX adapter: ml.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6554) · [nnom_matrix.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-52) · [LMX adapter: ml.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6554)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_198fe1634901afc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6719)

  this function is to add a new IO to current inited IO input, the targeted IO that the new IO will be added to output , the new IO

  **Call shape [`io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6719):**

  ```lm2
  ml\nnom\io_add_aux(input_targeted_io)
  ```

  **C implementation:** [nnom_layers.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-70)

  Source: [nnom_layers.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-67) · [nnom_layers.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-36) · [LMX adapter: ml.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6712)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bb2833491776c71f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1568)

  **Call shape [`kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1568):**

  ```lm2
  ml\kann\kann_layer_layernorm(input_in)
  ```

  **C implementation:** [kann.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-684)

  Source: [kann.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-210) · [LMX adapter: ml.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1563)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_51ca3601f1e5b66a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:210 (kann: kann_layer_layernorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-210) · [LMX adapter: ml.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1563)

- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1025)

  **Call shape [`kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1025):**

  ```lm2
  ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
  ```

  **C implementation:** [kann.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-586)

  Source: [kann.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-228) · [LMX adapter: ml.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1015)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a2070c4394c638ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:228 (kann: kann_layer_layernorm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-228) · [LMX adapter: ml.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1015)

- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5519)

  y = 1 - x

  **Call shape [`local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5519):**

  ```lm2
  ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
  ```

  **C implementation:** [nnom_local_q15.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1582)

  Source: [nnom_local_q15.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1581) · [nnom_local.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-886) · [LMX adapter: ml.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5509)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e6e93ebbba0b6e9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:887 (nnom: local_1_minor_z_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-887) · [LMX adapter: ml.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5509)

- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5484)

  add

  **Call shape [`local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5484):**

  ```lm2
  ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local_q15.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1496)

  Source: [nnom_local.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-873) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473) · [nnom_local.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-874) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_35ce1457cd6db1f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:874 (nnom: local_add_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-874) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5656)

  add

  **Call shape [`local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5656):**

  ```lm2
  ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1552)

  Source: [nnom_local.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-424) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645) · [nnom_local.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-425) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_25f0f68781d0f970).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:425 (nnom: local_add_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-425) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4734)

  **Call shape [`local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4734):**

  ```lm2
  ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **C implementation:** [nnom_local_q15.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1016)

  Source: [nnom_local.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-813) · [LMX adapter: ml.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4723) · [nnom_local.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-815) · [LMX adapter: ml.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4723)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_133c764da66c1ea2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:813 (nnom: local_dot_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-813) · [LMX adapter: ml.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4723)

- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4744)

  **Call shape [`local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4744):**

  ```lm2
  ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **C implementation:** [nnom_local_q15.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1034)

  Source: [nnom_local.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-820) · [LMX adapter: ml.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4723)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d189fe571d39b18f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:820 (nnom: local_dot_q15_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-820) · [LMX adapter: ml.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4723)

- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5181)

  **Call shape [`local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5181):**

  ```lm2
  ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **C implementation:** [nnom_local.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1120)

  Source: [nnom_local.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-381) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170) · [nnom_local.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-383) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e465bd1f2dd310f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:381 (nnom: local_dot_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-381) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170)

- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5193)

  matrix dot, it takes reorderd weight as input, (see dense layer for detail. this is basiclly a dense opt without bias)

  **Call shape [`local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5193):**

  ```lm2
  ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **C implementation:** [nnom_local.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1016)

  Source: [nnom_local.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-372) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170) · [nnom_local.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-374) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0066e4d819140266).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:374 (nnom: local_dot_q7_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-374) · [LMX adapter: ml.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5170)

- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5494)

  matrix ops q15

  **Call shape [`local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5494):**

  ```lm2
  ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local_q15.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1481)

  Source: [nnom_local_q15.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1480) · [nnom_local.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-871) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab994b9a68ea22f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:871 (nnom: local_mult_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-871) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5666)

  matrix ops

  **Call shape [`local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5666):**

  ```lm2
  ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1537)

  Source: [nnom_local.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1536) · [nnom_local.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-421) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_12671a65615b7f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:422 (nnom: local_mult_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-422) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5417)

  matrix operation Q15

  **Call shape [`local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5417):**

  ```lm2
  ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local_q15.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1527)

  Source: [nnom_local.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-852) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404) · [nnom_local.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-853) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c3de18ac2dffebc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:853 (nnom: local_multiple_add_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-853) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5590)

  take multiple blocks (>2) as input

  **Call shape [`local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5590):**

  ```lm2
  ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1584)

  Source: [nnom_local.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-430) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577) · [nnom_local.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-431) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e400495a2f4b932d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:431 (nnom: local_multiple_add_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-431) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5427)

  **Call shape [`local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5427):**

  ```lm2
  ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local_q15.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1545)

  Source: [nnom_local.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-859) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7b41d6f7cb8a8d1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:859 (nnom: local_multiple_mult_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-859) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5600)

  **Call shape [`local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5600):**

  ```lm2
  ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1602)

  Source: [nnom_local.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-437) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_26ca8bca21f5b1b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:437 (nnom: local_multiple_mult_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-437) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5437)

  **Call shape [`local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5437):**

  ```lm2
  ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local_q15.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1563)

  Source: [nnom_local.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-865) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a95edd4ff8d33653).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:865 (nnom: local_multiple_sub_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-865) · [LMX adapter: ml.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5404)

- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5610)

  **Call shape [`local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5610):**

  ```lm2
  ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **C implementation:** [nnom_local.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1620)

  Source: [nnom_local.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-443) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5a6a737658dea3b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:443 (nnom: local_multiple_sub_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-443) · [LMX adapter: ml.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5577)

- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5504)

  sub

  **Call shape [`local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5504):**

  ```lm2
  ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local_q15.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1511)

  Source: [nnom_local.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-876) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473) · [nnom_local.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-877) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_194e08b040fb2252).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:877 (nnom: local_sub_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-877) · [LMX adapter: ml.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5473)

- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5676)

  sub

  **Call shape [`local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5676):**

  ```lm2
  ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **C implementation:** [nnom_local.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1567)

  Source: [nnom_local.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-427) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645) · [nnom_local.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-428) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8674fc489d694411).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:428 (nnom: local_sub_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-428) · [LMX adapter: ml.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5645)

- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6885)

  **Call shape [`mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6885):**

  ```lm2
  ml\nnom\mult_run(input_layer)
  ```

  **C implementation:** [nnom_matrix.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-209)

  Source: [nnom_matrix.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-49) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a827a95ea21df106).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6565)

  **Call shape [`mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6565):**

  ```lm2
  ml\nnom\mult_s(input_config)
  ```

  **C implementation:** [nnom_matrix.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-46)

  Source: [nnom_matrix.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-54) · [LMX adapter: ml.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6554)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ed91d9abe44bc978).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7051)

  this function is to print sumarry

  **Call shape [`prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7051):**

  ```lm2
  ml\nnom\prediction_summary(input_pre)
  ```

  **C implementation:** [nnom_utils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-227)

  Source: [nnom_utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-226) · [nnom_utils.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-72) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_046bd9d5bc5d9112).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L6932)

  **Call shape [`sub_run`](../../docs/core_catalog/bindings/ml.lm2#L6932):**

  ```lm2
  ml\nnom\sub_run(input_layer)
  ```

  **C implementation:** [nnom_matrix.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-177)

  Source: [nnom_matrix.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-48) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_554a1cd4c69ddf83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6570)

  **Call shape [`sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6570):**

  ```lm2
  ml\nnom\sub_s(input_config)
  ```

  **C implementation:** [nnom_matrix.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-38)

  Source: [nnom_matrix.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-53) · [LMX adapter: ml.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6554)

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

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L6676)

  Activation

  **Call shape [`Activation`](../../docs/core_catalog/bindings/ml.lm2#L6676):**

  ```lm2
  ml\nnom\Activation(input_act)
  ```

  **C implementation:** [nnom_activation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-30)

  Source: [nnom_layers.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-90) · [LMX adapter: ml.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6669) · [nnom_activation.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-73) · [LMX adapter: ml.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6669)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_57e713cb0d2363b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:73 (nnom: Activation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-73) · [LMX adapter: ml.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6669)

- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4023)

  **Call shape [`AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4023):**

  ```lm2
  ml\nnom\AdvReLU(input_alpha input_max input_threshold)
  ```

  **C implementation:** [nnom_activation.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-87)

  Source: [nnom_activation.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-76) · [LMX adapter: ml.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4016)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_96aa3375eee406f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:76 (nnom: AdvReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-76) · [LMX adapter: ml.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4016)

- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4041)

  **Call shape [`LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4041):**

  ```lm2
  ml\nnom\LeakyReLU(input_alpha)
  ```

  **C implementation:** [nnom_activation.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-76)

  Source: [nnom_activation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-75) · [LMX adapter: ml.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4036)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f0c6fb462b668c3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:75 (nnom: LeakyReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-75) · [LMX adapter: ml.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4036)

- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6354)

  **Call shape [`ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6354):**

  ```lm2
  ml\nnom\ReLU()
  ```

  **C implementation:** [nnom_activation.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-65)

  Source: [nnom_activation.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-74) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_81822521dc0bb300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:74 (nnom: ReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-74) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4106)

  **Call shape [`Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4106):**

  ```lm2
  ml\nnom\Sigmoid(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-98)

  Source: [nnom_activation.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-77) · [LMX adapter: ml.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4101)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_631bb4434c300d55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:77 (nnom: Sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-77) · [LMX adapter: ml.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4101)

- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L4111)

  **Call shape [`TanH`](../../docs/core_catalog/bindings/ml.lm2#L4111):**

  ```lm2
  ml\nnom\TanH(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-109)

  Source: [nnom_activation.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-78) · [LMX adapter: ml.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4101)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_af9166d408ecf37e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:78 (nnom: TanH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-78) · [LMX adapter: ml.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4101)

- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4052)

  **Call shape [`act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4052):**

  ```lm2
  ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
  ```

  **C implementation:** [nnom_activation.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-301)

  Source: [nnom_activation.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-83) · [LMX adapter: ml.lm2:4045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4045)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ffc3592989af783c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:83 (nnom: act_adv_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-83) · [LMX adapter: ml.lm2:4045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4045)

- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4304)

  utils

  **Call shape [`act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4304):**

  ```lm2
  ml\nnom\act_get_dec_bit(input_type input_dec_bit)
  ```

  <a id="worked-capi_3a6ee1d1e020d8f3"></a>
  **LMX example · `act_get_dec_bit`**

  Compare the result of `act_get_dec_bit` with a reference value `expected` of the same type.

  ```lm2
  int32_t: observed := ml\nnom\act_get_dec_bit(givenType dec_bit)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  return the decimal bit if the activation will change the q format of the layer.

  </details>

  **C implementation:** [nnom_activation.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-364)

  Source: [nnom_activation.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-363) · [nnom_activation.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-89) · [LMX adapter: ml.lm2:4296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4296)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3a6ee1d1e020d8f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:90 (nnom: act_get_dec_bit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-90) · [LMX adapter: ml.lm2:4296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4296)

- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4082)

  **Call shape [`act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4082):**

  ```lm2
  ml\nnom\act_hard_sigmoid(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-351)

  Source: [nnom_activation.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-87) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5779c65283fd1d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:87 (nnom: act_hard_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-87) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4087)

  **Call shape [`act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4087):**

  ```lm2
  ml\nnom\act_hard_tanh(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-339)

  Source: [nnom_activation.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-86) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e78f1ca0ec9f4899).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:86 (nnom: act_hard_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-86) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4032)

  **Call shape [`act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4032):**

  ```lm2
  ml\nnom\act_leaky_relu(input_alpha)
  ```

  **C implementation:** [nnom_activation.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-289)

  Source: [nnom_activation.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-82) · [LMX adapter: ml.lm2:4027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4027)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_070df2774fa92636).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:82 (nnom: act_leaky_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-82) · [LMX adapter: ml.lm2:4027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4027)

- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6321)

  Activation APIs Softmax is not considered as activation in NNoM, Softmax is in layer API.

  **Call shape [`act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6321):**

  ```lm2
  ml\nnom\act_relu()
  ```

  **C implementation:** [nnom_activation.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-278)

  Source: [nnom_layers.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-180) · [LMX adapter: ml.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6315) · [nnom_activation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-81) · [LMX adapter: ml.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6315)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_50ec4b260ac8d5fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:81 (nnom: act_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-81) · [LMX adapter: ml.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6315)

- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4092)

  **Call shape [`act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4092):**

  ```lm2
  ml\nnom\act_sigmoid(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-327)

  Source: [nnom_activation.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-85) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a2a55bc5bae98281).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:85 (nnom: act_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-85) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4097)

  **Call shape [`act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4097):**

  ```lm2
  ml\nnom\act_tanh(input_dec_bit)
  ```

  **C implementation:** [nnom_activation.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-315)

  Source: [nnom_activation.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-84) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_43e77e2491ef2a2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:84 (nnom: act_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-84) · [LMX adapter: ml.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4077)

- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5264)

  a direct api on tensor

  **Call shape [`act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5264):**

  ```lm2
  ml\nnom\act_tensor_run(input_act input_tensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  a direct api to run activate a tensor

  </details>

  **C implementation:** [nnom_activation.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-383)

  Source: [nnom_activation.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-382) · [nnom_activation.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-68) · [LMX adapter: ml.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5255)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_13f3e328c1d7bf1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:69 (nnom: act_tensor_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-69) · [LMX adapter: ml.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5255)

- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L77)

  **Call shape [`activation_function`](../../docs/core_catalog/bindings/ml.lm2#L77):**

  ```lm2
  ml\afan_neural_network\activation_function(input_x input_func)
  ```

  **C implementation:** [neural_network.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-65)

  Source: [neural_network.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-52) · [LMX adapter: ml.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_4740df7b22b29d1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L83)

  **Call shape [`activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L83):**

  ```lm2
  ml\afan_neural_network\activation_function_derivative(input_x input_func)
  ```

  **C implementation:** [neural_network.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-82)

  Source: [neural_network.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-53) · [LMX adapter: ml.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_2e329ad92dbc0d2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6737)

  method

  **Call shape [`activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6737):**

  ```lm2
  ml\nnom\activation_run(input_layer)
  ```

  **C implementation:** [nnom_activation.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-132)

  Source: [nnom_activation.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-61) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_activation.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-62) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_914f42324f2871c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:62 (nnom: activation_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-62) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L318)

  **Call shape [`genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L318):**

  ```lm2
  ml\genann\genann_act_linear(input_ann input_a)
  ```

  **C implementation:** [genann.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-88)

  Source: [genann.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-101) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_44616543c9845426).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:101 (genann: genann_act_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-101) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L324)

  **Call shape [`genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L324):**

  ```lm2
  ml\genann\genann_act_relu(input_ann input_a)
  ```

  **C implementation:** [genann.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-100)

  Source: [genann.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-103) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2d8e8e01ac4b3902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: genann.h:103 (genann: genann_act_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-103) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L330)

  **Call shape [`genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L330):**

  ```lm2
  ml\genann\genann_act_sigmoid(input_ann input_a)
  ```

  **C implementation:** [genann.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-58)

  Source: [genann.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-98) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_4d937a0997541b3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:98 (genann: genann_act_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-98) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L336)

  **Call shape [`genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L336):**

  ```lm2
  ml\genann\genann_act_sigmoid_cached(input_ann input_a)
  ```

  **C implementation:** [genann.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-74)

  Source: [genann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-99) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_bb1da0ca84abfe93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:99 (genann: genann_act_sigmoid_cached)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-99) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L342)

  **Call shape [`genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L342):**

  ```lm2
  ml\genann\genann_act_tanh(input_ann input_a)
  ```

  **C implementation:** [genann.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-96)

  Source: [genann.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-102) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_6160f40b0554ee01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:102 (genann: genann_act_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-102) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L348)

  **Call shape [`genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L348):**

  ```lm2
  ml\genann\genann_act_threshold(input_ann input_a)
  ```

  **C implementation:** [genann.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-92)

  Source: [genann.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-100) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_e22b8ec1b9ecb5b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:100 (genann: genann_act_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-100) · [LMX adapter: ml.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L408)

  **Call shape [`genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L408):**

  ```lm2
  ml\genann\genann_init_sigmoid_lookup(input_ann)
  ```

  **C implementation:** [genann.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-64)

  Source: [genann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-97) · [LMX adapter: ml.lm2:404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-404)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_8a2901250e3e59f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:97 (genann: genann_init_sigmoid_lookup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-97) · [LMX adapter: ml.lm2:404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-404)

- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5454)

  alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

  **Call shape [`local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5454):**

  ```lm2
  ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
  ```

  **C implementation:** [nnom_local_q15.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1424)

  Source: [nnom_local_q15.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1422) · [nnom_local.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-894) · [LMX adapter: ml.lm2:5442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5442)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5662552879bc013e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:894 (nnom: local_adv_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-894) · [LMX adapter: ml.lm2:5442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5442)

- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5626)

  alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

  **Call shape [`local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5626):**

  ```lm2
  ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
  ```

  **C implementation:** [nnom_local.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1520)

  Source: [nnom_local.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1518) · [nnom_local.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-405) · [LMX adapter: ml.lm2:5615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5615)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d6b156f6fa4bf2d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:407 (nnom: local_adv_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-407) · [LMX adapter: ml.lm2:5615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5615)

- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5544)

  hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Call shape [`local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5544):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
  ```

  **C implementation:** [nnom_local_q15.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1337)

  Source: [nnom_local_q15.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1333) · [nnom_local.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-890) · [LMX adapter: ml.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5535)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f4e2f9cb4d15b702).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:890 (nnom: local_hard_sigmoid_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-890) · [LMX adapter: ml.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5535)

- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5702)

  hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Call shape [`local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5702):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
  ```

  **C implementation:** [nnom_local.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1363)

  Source: [nnom_local.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1359) · [nnom_local.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-409) · [LMX adapter: ml.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5693)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dcf8fd45aefc8217).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:413 (nnom: local_hard_sigmoid_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-413) · [LMX adapter: ml.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5693)

- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5552)

  hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

  **Call shape [`local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5552):**

  ```lm2
  ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
  ```

  **C implementation:** [nnom_local_q15.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1361)

  Source: [nnom_local_q15.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1357) · [nnom_local.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-891) · [LMX adapter: ml.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5535)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_78619ad717deac22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:891 (nnom: local_hard_tanh_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-891) · [LMX adapter: ml.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5535)

- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5710)

  hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

  **Call shape [`local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5710):**

  ```lm2
  ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
  ```

  **C implementation:** [nnom_local.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1387)

  Source: [nnom_local.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1383) · [nnom_local.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-415) · [LMX adapter: ml.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5693)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfb7cef443388be2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:419 (nnom: local_hard_tanh_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-419) · [LMX adapter: ml.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5693)

- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5468)

  alpha in q7 format with dec_bit=7

  **Call shape [`local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5468):**

  ```lm2
  ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
  ```

  **C implementation:** [nnom_local_q15.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1409)

  Source: [nnom_local_q15.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1408) · [nnom_local.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-893) · [LMX adapter: ml.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5459)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b2ed661f65366bdc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:893 (nnom: local_leaky_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-893) · [LMX adapter: ml.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5459)

- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5640)

  leaky relu

  **Call shape [`local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5640):**

  ```lm2
  ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alpha in q7 format with dec_bit=7

  </details>

  **C implementation:** [nnom_local.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1505)

  Source: [nnom_local.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1504) · [nnom_local.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-402) · [LMX adapter: ml.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5631)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc063375ee6308c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:403 (nnom: local_leaky_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-403) · [LMX adapter: ml.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5631)

- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5530)

  **Call shape [`local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5530):**

  ```lm2
  ml\nnom\local_relu_q15(input_data input_size)
  ```

  **C implementation:** [nnom_local_q15.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1397)

  Source: [nnom_local.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-892) · [LMX adapter: ml.lm2:5524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5524)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4ead1e2c9459960c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:892 (nnom: local_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-892) · [LMX adapter: ml.lm2:5524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5524)

- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5688)

  relu

  **Call shape [`local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5688):**

  ```lm2
  ml\nnom\local_relu_q7(input_data input_size)
  ```

  **C implementation:** [nnom_local.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1493)

  Source: [nnom_local.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-399) · [LMX adapter: ml.lm2:5681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5681) · [nnom_local.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-400) · [LMX adapter: ml.lm2:5681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5681)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b200530f3662577b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:400 (nnom: local_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-400) · [LMX adapter: ml.lm2:5681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5681)

- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5565)

  **Call shape [`local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5565):**

  ```lm2
  ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
  ```

  **C implementation:** [nnom_local_q15.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1470)

  Source: [nnom_local.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-895) · [LMX adapter: ml.lm2:5557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5557)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_65b0a0ed56fddd45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:895 (nnom: local_sigmoid_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-895) · [LMX adapter: ml.lm2:5557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5557)

- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5723)

  sigmoid

  **Call shape [`local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5723):**

  ```lm2
  ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
  ```

  **C implementation:** [nnom_local.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1423)

  Source: [nnom_local.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-393) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714) · [nnom_local.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-394) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_adc607277fd0289a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:394 (nnom: local_sigmoid_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-394) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714)

- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5572)

  **Call shape [`local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5572):**

  ```lm2
  ml\nnom\local_tanh_q15(input_data input_size input_int_width)
  ```

  **C implementation:** [nnom_local_q15.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1475)

  Source: [nnom_local.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-896) · [LMX adapter: ml.lm2:5557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5557)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_847018e101398e20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:896 (nnom: local_tanh_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-896) · [LMX adapter: ml.lm2:5557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5557)

- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5731)

  tanh

  **Call shape [`local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5731):**

  ```lm2
  ml\nnom\local_tanh_q7(input_data input_size input_int_width)
  ```

  **C implementation:** [nnom_local.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1456)

  Source: [nnom_local.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-396) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714) · [nnom_local.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-397) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_06fc2f1eed57e910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:397 (nnom: local_tanh_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-397) · [LMX adapter: ml.lm2:5714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5714)

<a id="example-capi_44616543c9845426"></a>
#### LMX example · `genann_act_linear`

Pass 3.25 to a neuron’s linear activation function with a live Genann network.

```lm2
LinearOutput:
    const: @ml\genann\genann: network
    return: double
    run:
        double: signal := 3.25
        return: ml\genann\genann_act_linear(network signal)
```

A linear activation passes through the input unchanged. Values above one, such as 3.25, remain intact.

[`genann_act_linear`](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_44616543c9845426) · [Reference inputs](../../docs/core_catalog/bindings/genann_genann.help.lm2#L62) · [Call check](../../docs/core_catalog/bindings/genann_genann.help.lm2#L77)

**Practical examples**

- [An independent network copy](../../docs/core_catalog/bindings/help/genann_genann.md#scenario-genann-independent-copy)
- [One learning step for a linear neuron](../../docs/core_catalog/bindings/help/genann_genann.md#scenario-genann-one-learning-step)

<a id="family-nn-normalize"></a>
### Normalization

| Arguments | Meaning and use |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Input vector of `dim_vec` elements and equally sized softmax output. |
| `layer`, `config` | Normalization layer and its settings. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6359)

  **Call shape [`Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6359):**

  ```lm2
  ml\nnom\Softmax()
  ```

  **C implementation:** [nnom_softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-35)

  Source: [nnom_softmax.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-41) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_46c5bc5403c19c25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4718)

  This softmax is a copy from ARM CMSIS implimentation as it was efficient and written in pure-C. original implementation: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

  **Call shape [`local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4718):**

  ```lm2
  ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
  ```

  **C implementation:** [nnom_local_q15.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1277)

  Source: [nnom_local_q15.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1275) · [nnom_local.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-889) · [LMX adapter: ml.lm2:4707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4707)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_542cee777b1c4e32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:889 (nnom: local_softmax_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-889) · [LMX adapter: ml.lm2:4707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4707)

- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5165)

  **Call shape [`local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5165):**

  ```lm2
  ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
  ```

  **C implementation:** [nnom_local.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1300)

  Source: [nnom_local.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-391) · [LMX adapter: ml.lm2:5157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5157)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c02dcdd3d953a14c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:391 (nnom: local_softmax_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-391) · [LMX adapter: ml.lm2:5157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5157)

- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6921)

  **Call shape [`softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6921):**

  ```lm2
  ml\nnom\softmax_build(input_layer)
  ```

  **C implementation:** [nnom_softmax.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-64)

  Source: [nnom_softmax.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-37) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8769ba6aa8761aae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L6927)

  method

  **Call shape [`softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L6927):**

  ```lm2
  ml\nnom\softmax_run(input_layer)
  ```

  **C implementation:** [nnom_softmax.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-76)

  Source: [nnom_softmax.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-35) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_softmax.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a726d091757f257c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6629)

  API

  **Call shape [`softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6629):**

  ```lm2
  ml\nnom\softmax_s(input_config)
  ```

  <a id="worked-capi_894971cd637f7729"></a>
  **LMX example · `softmax_s`**

  Save the address returned by `softmax_s` and check it before accessing the data.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\softmax_s(config)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [nnom_softmax.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-27)

  Source: [nnom_softmax.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-39) · [LMX adapter: ml.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6622) · [nnom_softmax.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-40) · [LMX adapter: ml.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6622)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_894971cd637f7729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-2"></a>
### Storage preparation and release

**Arguments:** `act`, `layer` — Activation object or layer whose allocated resources are released.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6686)

  activation delete

  **Call shape [`act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6686):**

  ```lm2
  ml\nnom\act_delete(input_act)
  ```

  **C implementation:** [nnom_activation.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-119)

  Source: [nnom_activation.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-65) · [LMX adapter: ml.lm2:6680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6680) · [nnom_activation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-66) · [LMX adapter: ml.lm2:6680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6680)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3df1ce437298ca0d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:66 (nnom: act_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-66) · [LMX adapter: ml.lm2:6680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6680)

- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6731)

  activation takes act instance which is created. therefore, it must be free when activation is deleted. this is the callback in layer->free

  **Call shape [`activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6731):**

  ```lm2
  ml\nnom\activation_free(input_layer)
  ```

  <a id="worked-capi_b56458dbcd3aa42c"></a>
  **LMX example · `activation_free`**

  Call `activation_free` once and compare the status with the one expected for this case.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\activation_free(layer)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nnom_activation.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-125)

  Source: [nnom_activation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-123) · [nnom_activation.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-63) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b56458dbcd3aa42c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:63 (nnom: activation_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-63) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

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

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4231)

  **Call shape [`AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4231):**

  ```lm2
  ml\nnom\AvgPool(input_k input_s input_pad_type)
  ```

  **C implementation:** [nnom_avgpool.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-52)

  Source: [nnom_avgpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-40) · [LMX adapter: ml.lm2:4223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4223)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f4a4d356e5c989d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5780)

  -- NN Constructers -- conv2d

  **Call shape [`Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5780):**

  ```lm2
  ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Conv2D
  multiplier of (output/input channel),
  shape of kernal, shape of strides, weight struct, bias struct

  </details>

  **C implementation:** [nnom_conv2d.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-108)

  Source: [nnom_conv2d.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-105) · [nnom_layers.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-105) · [LMX adapter: ml.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d1bac98886729aeb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5792)

  deconv2d

  **Call shape [`Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5792):**

  ```lm2
  ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  **C implementation:** [nnom_conv2d_trans.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-36)

  Source: [nnom_layers.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-110) · [LMX adapter: ml.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5764) · [nnom_conv2d_trans.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-45) · [LMX adapter: ml.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d017fa14440f2d0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5812)

  depthwise_convolution

  **Call shape [`DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5812):**

  ```lm2
  ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
  ```

  **C implementation:** [nnom_dw_conv2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-40)

  Source: [nnom_layers.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-114) · [LMX adapter: ml.lm2:5796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5796) · [nnom_dw_conv2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-37) · [LMX adapter: ml.lm2:5796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5796)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_84f445aaa4dd0370).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6339)

  **Call shape [`GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6339):**

  ```lm2
  ml\nnom\GlobalAvgPool()
  ```

  **C implementation:** [nnom_global_pool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-72)

  Source: [nnom_global_pool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-46) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_52283d103261f5b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6344)

  **Call shape [`GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6344):**

  ```lm2
  ml\nnom\GlobalMaxPool()
  ```

  **C implementation:** [nnom_global_pool.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-56)

  Source: [nnom_global_pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-45) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e7bdd389c54ea719).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6349)

  **Call shape [`GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6349):**

  ```lm2
  ml\nnom\GlobalSumPool()
  ```

  **C implementation:** [nnom_global_pool.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-89)

  Source: [nnom_global_pool.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-47) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f5a472fcb20d0c81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4239)

  Pooling

  **Call shape [`MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4239):**

  ```lm2
  ml\nnom\MaxPool(input_k input_s input_pad_type)
  ```

  **C implementation:** [nnom_maxpool.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-50)

  Source: [nnom_layers.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-77) · [LMX adapter: ml.lm2:4223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4223) · [nnom_maxpool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-57) · [LMX adapter: ml.lm2:4223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4223)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_e883d751f3e36176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4246)

  **Call shape [`SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4246):**

  ```lm2
  ml\nnom\SumPool(input_k input_s input_pad_type)
  ```

  **C implementation:** [nnom_sumpool.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-46)

  Source: [nnom_sumpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-40) · [LMX adapter: ml.lm2:4223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4223)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_65ea572fc88567fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6752)

  **Call shape [`avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6752):**

  ```lm2
  ml\nnom\avgpool_run(input_layer)
  ```

  **C implementation:** [nnom_avgpool.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-82)

  Source: [nnom_avgpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b4b6b3f2cea7c431).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6581)

  API

  **Call shape [`avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6581):**

  ```lm2
  ml\nnom\avgpool_s(input_config)
  ```

  **C implementation:** [nnom_avgpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-27)

  Source: [nnom_avgpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575) · [nnom_avgpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-39) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a7f1d37a6e29cf51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6779)

  method

  **Call shape [`conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6779):**

  ```lm2
  ml\nnom\conv2d_run(input_layer)
  ```

  **C implementation:** [nnom_conv2d.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-250)

  Source: [nnom_conv2d.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-66) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_conv2d.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-67) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a93424a245a88ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6424)

  API

  **Call shape [`conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6424):**

  ```lm2
  ml\nnom\conv2d_s(input_config)
  ```

  <a id="worked-capi_0d261bbe71c3ffac"></a>
  **LMX example · `conv2d_s`**

  Save the address returned by `conv2d_s` and check it before accessing the data.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\conv2d_s(config)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  a machine friendly api, with suffix _s for structured configuration.

  </details>

  **C implementation:** [nnom_conv2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-29)

  Source: [nnom_conv2d.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-28) · [nnom_conv2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-74) · [LMX adapter: ml.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6417)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0d261bbe71c3ffac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6790)

  method

  **Call shape [`conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6790):**

  ```lm2
  ml\nnom\conv2d_trans_run(input_layer)
  ```

  **C implementation:** [nnom_conv2d_trans.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-108)

  Source: [nnom_conv2d_trans.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_conv2d_trans.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-37) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5c9a262844cf3f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6431)

  API

  **Call shape [`conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6431):**

  ```lm2
  ml\nnom\conv2d_trans_s(input_config)
  ```

  **C implementation:** [nnom_conv2d_trans.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-23)

  Source: [nnom_conv2d_trans.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-43) · [LMX adapter: ml.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6417) · [nnom_conv2d_trans.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-44) · [LMX adapter: ml.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6417)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9bd9e56452ec791a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6840)

  **Call shape [`dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6840):**

  ```lm2
  ml\nnom\dw_conv2d_run(input_layer)
  ```

  **C implementation:** [nnom_dw_conv2d.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-95)

  Source: [nnom_dw_conv2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-33) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_627b5df4b8d7471a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6438)

  API

  **Call shape [`dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6438):**

  ```lm2
  ml\nnom\dw_conv2d_s(input_config)
  ```

  **C implementation:** [nnom_dw_conv2d.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-27)

  Source: [nnom_dw_conv2d.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-35) · [LMX adapter: ml.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6417) · [nnom_dw_conv2d.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-36) · [LMX adapter: ml.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6417)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_107c8e98a8918a2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6484)

  **Call shape [`global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6484):**

  ```lm2
  ml\nnom\global_avgpool_s(input_config)
  ```

  **C implementation:** [nnom_global_pool.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-33)

  Source: [nnom_global_pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-42) · [LMX adapter: ml.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6478)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5913414ae700843a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6491)

  API

  **Call shape [`global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6491):**

  ```lm2
  ml\nnom\global_maxpool_s(input_config)
  ```

  **C implementation:** [nnom_global_pool.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-23)

  Source: [nnom_global_pool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-40) · [LMX adapter: ml.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6478) · [nnom_global_pool.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-41) · [LMX adapter: ml.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6478)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d037d947e3ca8563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6497)

  **Call shape [`global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6497):**

  ```lm2
  ml\nnom\global_sumpool_s(input_config)
  ```

  **C implementation:** [nnom_global_pool.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-44)

  Source: [nnom_global_pool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-43) · [LMX adapter: ml.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6478)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_916786ad1381f1d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L514)

  **Call shape [`kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L514):**

  ```lm2
  ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
  ```

  **C implementation:** [kann.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-673)

  Source: [kann.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-223) · [LMX adapter: ml.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-507)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_871b7681e5076004).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:223 (kann: kann_new_weight_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-223) · [LMX adapter: ml.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-507)

- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L503)

  **Call shape [`kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L503):**

  ```lm2
  ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
  ```

  **C implementation:** [kann.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-672)

  Source: [kann.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-222) · [LMX adapter: ml.lm2:495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-495)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_cfa57dfb5e831ff7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:222 (kann: kann_new_weight_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-222) · [LMX adapter: ml.lm2:495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-495)

- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4371)

  **Call shape [`local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4371):**

  ```lm2
  ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-65)

  Source: [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349) · [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1bed58d69db1baf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:543 (nnom: local_avepool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4391)

  **Call shape [`local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4391):**

  ```lm2
  ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-21)

  Source: [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349) · [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5752fc759755568a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:527 (nnom: local_avepool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4822)

  **Call shape [`local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4822):**

  ```lm2
  ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-67)

  Source: [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801) · [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f1fee081f3f8de6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:83 (nnom: local_avepool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801)

- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4843)

  Those functions/tables below are partially modifed from CMSIS-NN lib https://github.com/ARM-software/CMSIS_5

  **Call shape [`local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4843):**

  ```lm2
  ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-23)

  Source: [nnom_local.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-64) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801) · [nnom_local.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-67) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fa7b98d5cce8863b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:67 (nnom: local_avepool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-67) · [LMX adapter: ml.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4801)

- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4218)

  **Call shape [`local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4218):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local_q15.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-604)

  Source: [nnom_local.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-692) · [LMX adapter: ml.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4184) · [nnom_local.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-707) · [LMX adapter: ml.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4184)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d856c336749a3fe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:692 (nnom: local_conv_trans_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-692) · [LMX adapter: ml.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4184)

- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4179)

  **Call shape [`local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4179):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-605)

  Source: [nnom_local.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-233) · [LMX adapter: ml.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4145) · [nnom_local.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-248) · [LMX adapter: ml.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4145)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a270b6ea6a5b79aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:233 (nnom: local_conv_trans_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-233) · [LMX adapter: ml.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4145)

- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4621)

  **Call shape [`local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4621):**

  ```lm2
  ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local_q15.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-497)

  Source: [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585) · [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfda8a7e6afdaeb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:667 (nnom: local_convolve_CHW_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5071)

  **Call shape [`local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5071):**

  ```lm2
  ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-497)

  Source: [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035) · [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_efe2b540a0a51020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:208 (nnom: local_convolve_CHW_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4648)

  **Call shape [`local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4648):**

  ```lm2
  ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local_q15.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-420)

  Source: [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585) · [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_aae3cce675cf2043).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:643 (nnom: local_convolve_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5098)

  **Call shape [`local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5098):**

  ```lm2
  ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-421)

  Source: [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035) · [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a70ab1e9c57dd75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:183 (nnom: local_convolve_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4675)

  **Call shape [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4675):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local_q15.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-796)

  Source: [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585) · [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d2897f108f255f7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:739 (nnom: local_depthwise_separable_conv_CHW_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5125)

  **Call shape [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5125):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-794)

  Source: [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035) · [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7fc4c3d2e3704bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:280 (nnom: local_depthwise_separable_conv_CHW_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4702)

  **Call shape [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4702):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local_q15.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-724)

  Source: [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585) · [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_21748bc3c4387762).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:714 (nnom: local_depthwise_separable_conv_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4585)

- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5152)

  **Call shape [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5152):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **C implementation:** [nnom_local.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-722)

  Source: [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035) · [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f7c0467fd2f7dc53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:255 (nnom: local_depthwise_separable_conv_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5035)

- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4494)

  **Call shape [`local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4494):**

  ```lm2
  ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-156)

  Source: [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473) · [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_408d82f162886641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:574 (nnom: local_maxpool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473)

- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4513)

  **Call shape [`local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4513):**

  ```lm2
  ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-112)

  Source: [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473) · [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f443cabe83bb9114).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:559 (nnom: local_maxpool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4473)

- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4868)

  **Call shape [`local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4868):**

  ```lm2
  ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-158)

  Source: [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848) · [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4ffc1ce146e3a577).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:115 (nnom: local_maxpool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4888)

  modified from CMSIS-NN test_ref

  **Call shape [`local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4888):**

  ```lm2
  ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-114)

  Source: [nnom_local.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-99) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848) · [nnom_local.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-100) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4adb7d56989960f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:100 (nnom: local_maxpool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-100) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4411)

  **Call shape [`local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4411):**

  ```lm2
  ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-277)

  Source: [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349) · [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_40b437190c6ce622).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:605 (nnom: local_sumpool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4431)

  **Call shape [`local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4431):**

  ```lm2
  ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local_q15.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-203)

  Source: [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349) · [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a90846fde5fd2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:589 (nnom: local_sumpool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4349)

- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4907)

  **Call shape [`local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4907):**

  ```lm2
  ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-279)

  Source: [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848) · [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fc4cd25a95722229).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:145 (nnom: local_sumpool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4926)

  **Call shape [`local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4926):**

  ```lm2
  ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **C implementation:** [nnom_local.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-206)

  Source: [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848) · [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b060a1ac8c5c4e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:130 (nnom: local_sumpool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4848)

- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6880)

  **Call shape [`maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6880):**

  ```lm2
  ml\nnom\maxpool_run(input_layer)
  ```

  **C implementation:** [nnom_maxpool.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-134)

  Source: [nnom_maxpool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-53) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a5a2f23e1621dee7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6587)

  API

  **Call shape [`maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6587):**

  ```lm2
  ml\nnom\maxpool_s(input_config)
  ```

  **C implementation:** [nnom_maxpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-27)

  Source: [nnom_maxpool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-55) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575) · [nnom_maxpool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-56) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0b65c94c7823725a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6944)

  sum pooling, dynamic change Q format, must be used in the last layer before softmax in current version

  **Call shape [`sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6944):**

  ```lm2
  ml\nnom\sumpool_run(input_layer)
  ```

  **C implementation:** [nnom_sumpool.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-73)

  Source: [nnom_sumpool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-72) · [nnom_sumpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-36) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_fdc32026d48dbc88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6593)

  API

  **Call shape [`sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6593):**

  ```lm2
  ml\nnom\sumpool_s(input_config)
  ```

  **C implementation:** [nnom_sumpool.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-22)

  Source: [nnom_sumpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575) · [nnom_sumpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-39) · [LMX adapter: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9ef586fe6bf43d25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-layer"></a>
### Layers and model execution

| Arguments | Meaning and use |
| --- | --- |
| `layer`, `in` | Existing layer or input node when constructing a convolution layer. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Filter count, kernel dimensions and input length. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Stride, edge padding and dilation along the relevant axes. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6747)

  **Call shape [`avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6747):**

  ```lm2
  ml\nnom\avgpool_build(input_layer)
  ```

  **C implementation:** [nnom_avgpool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-65)

  Source: [nnom_layers.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-143) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b315f5ec8287d934).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251)

  method

  **Call form `avgpooling_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_avgpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-34) · [LMX description: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-118) · [nnom_avgpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-35) · [LMX description: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6768)

  **Call shape [`conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6768):**

  ```lm2
  ml\nnom\conv2d_build(input_layer)
  ```

  **C implementation:** [nnom_conv2d.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-196)

  Source: [nnom_conv2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-68) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bc35a819feb51921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6784)

  **Call shape [`conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6784):**

  ```lm2
  ml\nnom\conv2d_trans_build(input_layer)
  ```

  **C implementation:** [nnom_conv2d_trans.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-60)

  Source: [nnom_conv2d_trans.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-38) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8bd5c8a849d86c56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5829)

  utils

  **Call shape [`conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5829):**

  ```lm2
  ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <a id="worked-capi_032f6e5c78f77aff"></a>
  **LMX example · `conv_output_length`**

  Compare the result of `conv_output_length` with a threshold of 16, including the boundary.

  ```lm2
  uint32_t: measured := ml\nnom\conv_output_length(input_length filter_size padding stride dilation)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  keras's implementation.
  source: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

  </details>

  **C implementation:** [nnom_conv2d.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-183)

  Source: [nnom_conv2d.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-181) · [nnom_conv2d.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-71) · [LMX adapter: ml.lm2:5817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5817)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_032f6e5c78f77aff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5839)

  utils

  **Call shape [`conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5839):**

  ```lm2
  ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  utils, keras method
  https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
  https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

  </details>

  **C implementation:** [nnom_conv2d_trans.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-52)

  Source: [nnom_conv2d_trans.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-49) · [nnom_conv2d_trans.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-40) · [LMX adapter: ml.lm2:5817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5817)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5effbaa04c5f3e97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6835)

  method

  **Call shape [`dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6835):**

  ```lm2
  ml\nnom\dw_conv2d_build(input_layer)
  ```

  **C implementation:** [nnom_dw_conv2d.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-53)

  Source: [nnom_dw_conv2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-31) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_dw_conv2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-32) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6b140c4bff2eac4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6857)

  method

  **Call shape [`global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6857):**

  ```lm2
  ml\nnom\global_pool_build(input_layer)
  ```

  **C implementation:** [nnom_global_pool.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-106)

  Source: [nnom_global_pool.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-37) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_global_pool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_905a1895b075a791).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1197)

  **Call shape [`kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1197):**

  ```lm2
  ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
  ```

  **C implementation:** [kann.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-756)

  Source: [kann.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-215) · [LMX adapter: ml.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1186)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ebe1036791aff840).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:215 (kann: kann_layer_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-215) · [LMX adapter: ml.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1186)

- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1237)

  **Call shape [`kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1237):**

  ```lm2
  ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
  ```

  **C implementation:** [kann.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-749)

  Source: [kann.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-214) · [LMX adapter: ml.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1222)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7d31f94c2ec246a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:214 (kann: kann_layer_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-214) · [LMX adapter: ml.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1222)

- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6875)

  method

  **Call shape [`maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6875):**

  ```lm2
  ml\nnom\maxpool_build(input_layer)
  ```

  **C implementation:** [nnom_maxpool.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-101)

  Source: [nnom_maxpool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-51) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_maxpool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-52) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a220b2beb5d5ba6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6938)

  method

  **Call shape [`sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6938):**

  ```lm2
  ml\nnom\sumpool_build(input_layer)
  ```

  **C implementation:** [nnom_sumpool.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-60)

  Source: [nnom_sumpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-34) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_sumpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-35) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d48fceb1a8b718ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-3"></a>
### Storage preparation and release

**Arguments:** `layer` — Convolution layer whose work storage is released.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6773)

  **Call shape [`conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6773):**

  ```lm2
  ml\nnom\conv2d_free(input_layer)
  ```

  <a id="worked-capi_ca165b49f3865489"></a>
  **LMX example · `conv2d_free`**

  Call `conv2d_free` once and compare the status with the one expected for this case.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\conv2d_free(layer)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nnom_conv2d.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-237)

  Source: [nnom_conv2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-69) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ca165b49f3865489).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="purpose-recurrent"></a>
## Recurrent layers

| Arguments | Meaning and use |
| --- | --- |
| `cell`, `layer`, `config` | Recurrent cell/layer and configuration. |
| `in`, `h0`, `n1`, `rnn_flag` | Input node, initial hidden state, neuron count and recurrence mode. |
| `offset`, `par` | Offset and parameter array when constructing a layer from existing weights. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7069)

  the state buffer and computational buffer shape of the cell

  **Call shape [`gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7069):**

  ```lm2
  ml\nnom\gru_cell_build(input_cell)
  ```

  **C implementation:** [nnom_gru_cell.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-59)

  Source: [nnom_gru_cell.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-58) · [nnom_gru_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-53) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cead04f548dd7a16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7074)

  **Call shape [`gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7074):**

  ```lm2
  ml\nnom\gru_cell_free(input_cell)
  ```

  **C implementation:** [nnom_gru_cell.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-53)

  Source: [nnom_gru_cell.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-52) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4d6be1710260f93d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7079)

  **Call shape [`gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7079):**

  ```lm2
  ml\nnom\gru_cell_run(input_cell)
  ```

  **C implementation — source variants:** [nnom_gru_cell.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-119) · [nnom_gru_cell.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-231)

  Source: [nnom_gru_cell.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-54) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f6c4ee06d263f9bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6509)

  gru

  **Call shape [`gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6509):**

  ```lm2
  ml\nnom\gru_cell_s(input_config)
  ```

  <a id="worked-capi_2b8e9b65e34516af"></a>
  **LMX example · `gru_cell_s`**

  Save the address returned by `gru_cell_s` and check it before accessing the data.

  ```lm2
  @ml\nnom\nnom_rnn_cell_t: address := ml\nnom\gru_cell_s(config)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [nnom_gru_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-27)

  Source: [nnom_gru_cell.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-49) · [LMX adapter: ml.lm2:6502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6502) · [nnom_gru_cell.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-50) · [LMX adapter: ml.lm2:6502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6502)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2b8e9b65e34516af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1115)

  **Call shape [`kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1115):**

  ```lm2
  ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
  ```

  **C implementation:** [kann.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-694)

  Source: [kann.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-213) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ddaf17ea1b0d3ae3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:213 (kann: kann_layer_gru)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-213) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1043)

  **Call shape [`kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1043):**

  ```lm2
  ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **C implementation:** [kann.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-619)

  Source: [kann.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-230) · [LMX adapter: ml.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_cd5a75817eead49e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:230 (kann: kann_layer_gru2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-230) · [LMX adapter: ml.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1122)

  **Call shape [`kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1122):**

  ```lm2
  ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
  ```

  **C implementation:** [kann.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-707)

  Source: [kann.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-212) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_84523910109e65c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:212 (kann: kann_layer_lstm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-212) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1129)

  **Call shape [`kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1129):**

  ```lm2
  ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
  ```

  **C implementation:** [kann.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-686)

  Source: [kann.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-211) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e9efbc4031a6bc95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:211 (kann: kann_layer_rnn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-211) · [LMX adapter: ml.lm2:1107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1053)

  **Call shape [`kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1053):**

  ```lm2
  ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **C implementation:** [kann.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-601)

  Source: [kann.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-229) · [LMX adapter: ml.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1b39da2d0e0285b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:229 (kann: kann_layer_rnn2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-229) · [LMX adapter: ml.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1766)

  **Call shape [`kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1766):**

  ```lm2
  ml\kann\kann_rnn_end(input_a)
  ```

  **C implementation:** [kann.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-218)

  Source: [kann.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-180) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9a5589fb03d23b7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:180 (kann: kann_rnn_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-180) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1772)

  Get an RNN ready for continuous feeding

  **Call shape [`kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1772):**

  ```lm2
  ml\kann\kann_rnn_start(input_a)
  ```

  **C implementation:** [kann.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-202)

  Source: [kann.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-173) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750) · [kann.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-178) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_93e9f7f09fae7151).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:178 (kann: kann_rnn_start)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-178) · [LMX adapter: ml.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7084)

  **Call shape [`lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7084):**

  ```lm2
  ml\nnom\lstm_cell_free(input_cell)
  ```

  **C implementation:** [nnom_lstm_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-57)

  Source: [nnom_lstm_cell.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-56) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f44b3b92028ee8aa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7090)

  the state buffer and computational buffer shape of the cell

  **Call shape [`lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7090):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_build(input_cell)
  ```

  **C implementation:** [nnom_lstm_cell.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-87)

  Source: [nnom_lstm_cell.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-86) · [nnom_lstm_cell.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-57) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bce640b5ca2ea43a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7096)

  Q7 input output Q7 weights Q15 states and intermediate buffer

  **Call shape [`lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7096):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_run(input_cell)
  ```

  **C implementation — source variants:** [nnom_lstm_cell.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-121) · [nnom_lstm_cell.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-230)

  Source: [nnom_lstm_cell.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-118) · [nnom_lstm_cell.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-58) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_44b0f0afab157e7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6549)

  LSTM

  **Call shape [`lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6549):**

  ```lm2
  ml\nnom\lstm_cell_s(input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LSTM RNN
  unit = output shape
  type of activation

  </details>

  **C implementation:** [nnom_lstm_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-30)

  Source: [nnom_lstm_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-27) · [nnom_lstm_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-53) · [LMX adapter: ml.lm2:6542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6542)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_235e70255d7117bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6906)

  **Call shape [`rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6906):**

  ```lm2
  ml\nnom\rnn_build(input_layer)
  ```

  **C implementation:** [nnom_rnn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-85)

  Source: [nnom_rnn.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-78) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5fe943347f07293d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6911)

  **Call shape [`rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6911):**

  ```lm2
  ml\nnom\rnn_free(input_layer)
  ```

  **C implementation:** [nnom_rnn.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-72)

  Source: [nnom_rnn.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-79) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5db5e62420f1d8c5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6916)

  **Call shape [`rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6916):**

  ```lm2
  ml\nnom\rnn_run(input_layer)
  ```

  **C implementation:** [nnom_rnn.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-135)

  Source: [nnom_rnn.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-77) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9a63beb3031bf751).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5359)

  rnn layer

  **Call shape [`rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5359):**

  ```lm2
  ml\nnom\rnn_s(input_cell input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RNN

  </details>

  **C implementation:** [nnom_rnn.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-27)

  Source: [nnom_rnn.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-26) · [nnom_rnn.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-74) · [LMX adapter: ml.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5351)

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

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6329)

  **Call shape [`BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6329):**

  ```lm2
  ml\nnom\BaseLayer()
  ```

  **C implementation:** [nnom_baselayer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-32)

  Source: [nnom_baselayer.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-37) · [LMX adapter: ml.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6324)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_879a6f3c3a9ac4b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L5746)

  fully connected, dense

  **Call shape [`Dense`](../../docs/core_catalog/bindings/ml.lm2#L5746):**

  ```lm2
  ml\nnom\Dense(input_output_unit input_w input_b)
  ```

  **C implementation:** [nnom_dense.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-72)

  Source: [nnom_layers.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-118) · [LMX adapter: ml.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5736) · [nnom_dense.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-57) · [LMX adapter: ml.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5736)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b5a683238367e985).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L4259)

  Layer APIs ****** (a summary for each individual layer's files)

  **Call shape [`Input`](../../docs/core_catalog/bindings/ml.lm2#L4259):**

  ```lm2
  ml\nnom\Input(input_input_shape input_p_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  input/output

  </details>

  **C implementation:** [nnom_input.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-73)

  Source: [nnom_layers.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-70) · [LMX adapter: ml.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4251) · [nnom_input.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-50) · [LMX adapter: ml.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4251)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b3305d4318f040dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L4270)

  **Call shape [`Output`](../../docs/core_catalog/bindings/ml.lm2#L4270):**

  ```lm2
  ml\nnom\Output(input_output_shape input_p_buf)
  ```

  **C implementation:** [nnom_output.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-37)

  Source: [nnom_output.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-37) · [LMX adapter: ml.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4263)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7b968485d5f1165c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6537)

  API

  **Call shape [`baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6537):**

  ```lm2
  ml\nnom\baselayer_s(input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this layer copys the input to the output

  </details>

  **C implementation:** [nnom_baselayer.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-24)

  Source: [nnom_baselayer.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-22) · [nnom_baselayer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-35) · [LMX adapter: ml.lm2:6531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6531)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_85e99524301a214e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7245)

  check version

  **Call shape [`check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7245):**

  ```lm2
  ml\nnom\check_model_version(input_model_version)
  ```

  <a id="worked-capi_b59815fbe3f89038"></a>
  **LMX example · `check_model_version`**

  Call `check_model_version` once and compare the status with the one expected for this case.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\check_model_version(model_version)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nnom.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1091)

  Source: [nnom.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-401) · [LMX adapter: ml.lm2:7239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7239) · [nnom.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-402) · [LMX adapter: ml.lm2:7239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7239)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b59815fbe3f89038).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:402 (nnom: check_model_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-402) · [LMX adapter: ml.lm2:7239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7239)

- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L6807)

  method

  **Call shape [`default_build`](../../docs/core_catalog/bindings/ml.lm2#L6807):**

  ```lm2
  ml\nnom\default_build(input_layer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is call while output shape is not defined.
  this will set the output shape same as input shape, and it set only the primary IO
  this cannot be used as first layer, of course...

  </details>

  **C implementation:** [nnom_baselayer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-64)

  Source: [nnom_baselayer.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-61) · [nnom_baselayer.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-31) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ec892534d84d7f2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6818)

  **Call shape [`dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6818):**

  ```lm2
  ml\nnom\dense_build(input_layer)
  ```

  **C implementation:** [nnom_dense.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-138)

  Source: [nnom_dense.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-52) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_261d3653ea76cab2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6829)

  **Call shape [`dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6829):**

  ```lm2
  ml\nnom\dense_run(input_layer)
  ```

  **C implementation:** [nnom_dense.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-190)

  Source: [nnom_dense.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-53) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_d88ace2fc91d6e4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6461)

  API

  **Call shape [`dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6461):**

  ```lm2
  ml\nnom\dense_s(input_config)
  ```

  **C implementation:** [nnom_dense.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-27)

  Source: [nnom_dense.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-55) · [LMX adapter: ml.lm2:6455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6455) · [nnom_dense.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-56) · [LMX adapter: ml.lm2:6455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6455)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_17718a848611767f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L137)

  **Call shape [`forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L137):**

  ```lm2
  ml\afan_neural_network\forward_propagation(input_network input_input)
  ```

  **C implementation:** [neural_network.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-145)

  Source: [neural_network.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-50) · [LMX adapter: ml.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_ed0faad8871e1ca0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

  <a id="scenario-more_science_linear_neuron"></a>
  **A neuron with an explicit weight and bias**

  Create input and output layers with one neuron each. With linear activation, set weight 2 and bias 1 so the network computes y=2x+1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/micro_mlp_afan_neural_network.lm2"

  LinearNeuron:
      return: int
      run:
          [2]int: sizes := [1, 1]
          [1]double: input := [3]
          @ml\afan_neural_network\NeuralNetwork: net := ml\create_network(2 @sizes[0] AfanNeuralNetworkNative\linearActivation() AfanNeuralNetworkNative\meanSquaredError())
          Standard\assert(net != 0)
          net\layers[1]\neurons[0]\weights[0] := 2
          net\layers[1]\neurons[0]\bias := 1
          ml\forward_propagation(net @input[0])
          Standard\assert(net\layers[1]\neurons[0]\output = 7)
          ml\free_network(net)
          Standard\puts("linear neuron: 2 * 3 + 1 = 7")
          return: 0
  ```

  Input 3 produces output 7. Explicit parameters remove dependence on random initialization; release the network afterward.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.lm3&lang=en&ref=main#line-1)

- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L6863)

  method

  **Call shape [`input_build`](../../docs/core_catalog/bindings/ml.lm2#L6863):**

  ```lm2
  ml\nnom\input_build(input_layer)
  ```

  **C implementation:** [nnom_input.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-111)

  Source: [nnom_input.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-44) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_input.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-45) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_eada87de9c55a63c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L6869)

  run

  **Call shape [`input_run`](../../docs/core_catalog/bindings/ml.lm2#L6869):**

  ```lm2
  ml\nnom\input_run(input_layer)
  ```

  **C implementation:** [nnom_input.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-126)

  Source: [nnom_layers.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-151) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_input.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-46) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_365637df43c4e0d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L6520)

  API

  **Call shape [`input_s`](../../docs/core_catalog/bindings/ml.lm2#L6520):**

  ```lm2
  ml\nnom\input_s(input_config)
  ```

  **C implementation:** [nnom_input.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-22)

  Source: [nnom_input.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-48) · [LMX adapter: ml.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6514) · [nnom_input.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-49) · [LMX adapter: ml.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6514)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_797ff6c24f1b6fac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1077)

  **Call shape [`kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1077):**

  ```lm2
  ml\kann\kann_layer_dense(input_in input_n1)
  ```

  **C implementation:** [kann.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-682)

  Source: [kann.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-208) · [LMX adapter: ml.lm2:1070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1070)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5937fef36b75437e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:208 (kann: kann_layer_dense)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-208) · [LMX adapter: ml.lm2:1070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1070)

- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1010)

  **Call shape [`kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1010):**

  ```lm2
  ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
  ```

  **C implementation:** [kann.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-568)

  Source: [kann.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-226) · [LMX adapter: ml.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-998)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_f1ef295ef8008cfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:226 (kann: kann_layer_dense2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-226) · [LMX adapter: ml.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-998)

- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1065)

  **Call shape [`kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1065):**

  ```lm2
  ml\kann\kann_layer_dropout(input_t input_r)
  ```

  **C implementation:** [kann.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-683)

  Source: [kann.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-209) · [LMX adapter: ml.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1058)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9fa3884abd5fdc76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:209 (kann: kann_layer_dropout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-209) · [LMX adapter: ml.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1058)

- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L993)

  **Call shape [`kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L993):**

  ```lm2
  ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
  ```

  **C implementation:** [kann.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-578)

  Source: [kann.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-227) · [LMX adapter: ml.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d785943dd9d0e262).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:227 (kann: kann_layer_dropout2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-227) · [LMX adapter: ml.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-981)

- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L491)

  common layers

  **Call shape [`kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L491):**

  ```lm2
  ml\kann\kann_layer_input(input_n1)
  ```

  **C implementation:** [kann.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-675)

  Source: [kann.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-206) · [LMX adapter: ml.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485) · [kann.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-207) · [LMX adapter: ml.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_3b7ed1a0529eb21b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:207 (kann: kann_layer_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-207) · [LMX adapter: ml.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485)

- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5312)

  compile as functional model

  **Call shape [`model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5312):**

  ```lm2
  ml\nnom\model_compile(input_m input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  a compiler can be use for both sequencial / functional model.
  the output layer is optional only when the model is single output model
  in this case, if output = NULL, the compile can find it by its own.

  </details>

  **C implementation:** [nnom.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-923)

  Source: [nnom.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-920) · [nnom.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-395) · [LMX adapter: ml.lm2:5303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5303)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6f9957fd5ab7ac5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:396 (nnom: model_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-396) · [LMX adapter: ml.lm2:5303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5303)

- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7014)

  **Call shape [`model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7014):**

  ```lm2
  ml\nnom\model_io_format(input_m)
  ```

  **C implementation:** [nnom_utils.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-376)

  Source: [nnom_utils.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-85) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4af639a35d49546d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L6988)

  run a prediction

  **Call shape [`model_run`](../../docs/core_catalog/bindings/ml.lm2#L6988):**

  ```lm2
  ml\nnom\model_run(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  run all layers.

  </details>

  **C implementation:** [nnom.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1070)

  Source: [nnom.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1069) · [nnom.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-397) · [LMX adapter: ml.lm2:6982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6982)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_bfc2dba0cdc0c6c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:398 (nnom: model_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-398) · [LMX adapter: ml.lm2:6982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6982)

- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5280)

  callback, called after each layer has finished the calculation. this callback must return NN_SUCCESS for continually run the model. otherwise, model will be returned with the ERROR code. this function return NN_LENGTH_ERROR if the callback is already set to other.

  **Call shape [`model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5280):**

  ```lm2
  ml\nnom\model_set_callback(input_m input_layer_callback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  callback, called after each layer has finished the calculation.

  </details>

  **C implementation:** [nnom.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1076)

  Source: [nnom.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1075) · [nnom.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-404) · [LMX adapter: ml.lm2:5269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5269)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_cfe9fa3a0141f2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:407 (nnom: model_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-407) · [LMX adapter: ml.lm2:5269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5269)

- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7019)

  **Call shape [`model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7019):**

  ```lm2
  ml\nnom\model_stat(input_m)
  ```

  **C implementation:** [nnom_utils.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-338)

  Source: [nnom_utils.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-83) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_32bbf2f276fc0b62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L6978)

  Model APIs create or init a model

  **Call shape [`new_model`](../../docs/core_catalog/bindings/ml.lm2#L6978):**

  ```lm2
  ml\nnom\new_model(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  when model=NULL, it create a new sequential model

  </details>

  **C implementation:** [nnom.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-271)

  Source: [nnom.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-270) · [nnom.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-390) · [LMX adapter: ml.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6972)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_498bf0d217341b38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:392 (nnom: new_model)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-392) · [LMX adapter: ml.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6972)

- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5327)

  -------------------------------

  **Call shape [`nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5327):**

  ```lm2
  ml\nnom\nnom_predict(input_m input_label input_prob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  stand alone prediction API
  this api test one set of data, return the prediction
  return the predicted label
  return NN_ARGUMENT_ERROR if parameter error

  stand alone prediction API
  this api test one set of data, return the prediction

  </details>

  **C implementation:** [nnom_utils.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-258)

  Source: [nnom_utils.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-256) · [nnom_utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-75) · [LMX adapter: ml.lm2:5317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5317)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9bb8b97fe73956c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce)

  method

  **Call form `output_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [nnom_output.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-31) · [LMX description: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-278) · [nnom_output.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-32) · [LMX description: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L6890)

  **Call shape [`output_run`](../../docs/core_catalog/bindings/ml.lm2#L6890):**

  ```lm2
  ml\nnom\output_run(input_layer)
  ```

  **C implementation:** [nnom_output.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-51)

  Source: [nnom_output.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-33) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a9a3ade886a2bd94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L6526)

  API

  **Call shape [`output_s`](../../docs/core_catalog/bindings/ml.lm2#L6526):**

  ```lm2
  ml\nnom\output_s(input_config)
  ```

  **C implementation:** [nnom_output.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-23)

  Source: [nnom_output.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-35) · [LMX adapter: ml.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6514) · [nnom_output.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-36) · [LMX adapter: ml.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6514)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ecbc3275ff6b24d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5298)

  create a prediction input model, the buf pointer to the softwmax output (Temporary, this can be extract from model) the size of softmax output (the num of lable) the top k that wants to record.

  **Call shape [`prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5298):**

  ```lm2
  ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
  ```

  **C implementation:** [nnom_utils.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-64)

  Source: [nnom_utils.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-60) · [nnom_utils.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-47) · [LMX adapter: ml.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5285)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b25a2c00478f9bf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7037)

  to mark prediction finished

  **Call shape [`prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7037):**

  ```lm2
  ml\nnom\prediction_end(input_pre)
  ```

  **C implementation:** [nnom_utils.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-166)

  Source: [nnom_utils.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-60) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024) · [nnom_utils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-61) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_3089477e869b9d37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7044)

  print matrix

  **Call shape [`prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7044):**

  ```lm2
  ml\nnom\prediction_matrix(input_pre)
  ```

  **C implementation:** [nnom_utils.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-178)

  Source: [nnom_utils.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-66) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024) · [nnom_utils.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-67) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_184b12dbf19edc84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5346)

  after a new data is set in input feed data to prediction input the current label, (range from 0 to total number of label -1) (the current input data should be set by user manully to the input buffer of the model.)

  **Call shape [`prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5346):**

  ```lm2
  ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
  ```

  **C implementation:** [nnom_utils.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-88)

  Source: [nnom_utils.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-84) · [nnom_utils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-58) · [LMX adapter: ml.lm2:5332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5332)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_9d79686e9c412ecd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7058)

  print top-k

  **Call shape [`prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7058):**

  ```lm2
  ml\nnom\prediction_top_k(input_pre)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  top-k

  </details>

  **C implementation:** [nnom_utils.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-209)

  Source: [nnom_utils.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-208) · [nnom_utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-69) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ab902d08ea3043b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7708)

  **Call shape [`xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7708):**

  ```lm2
  ml\tinn\xtpredict(input_arg1 input_in)
  ```

  **C implementation:** [Tinn.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-97)

  Source: [Tinn.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-28) · [LMX adapter: ml.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_443aee4db27f1894).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:28 (tinn: xtpredict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-28) · [LMX adapter: ml.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7701)

  <a id="scenario-more_science_two_stage_sigmoid"></a>
  **Two successive sigmoid neurons**

  A Tinn network has one input, one hidden neuron, and one output. Set weights 0.5 and 2, and biases 0 and −1; each neuron applies the sigmoid 1/(1+exp(−x)).

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"
  include: "../bindings/math.lm2"

  TwoStageSigmoid:
      return: int
      run:
          ml\tinn\Tinn: net := ml\xtbuild(1 1 1)
          Standard\assert(net\w != 0 && net\b != 0 && net\h != 0 && net\o != 0)
          net\w[0] := 0.5
          net\x[0] := 2
          net\b[0] := 0
          net\b[1] := -1
          [1]float: input := [2]
          const: @float: out := ml\xtpredict(net @input[0])
          double:
              hidden := 1 / (1 + math\exp(-1.0))
              expected := 1 / (1 + math\exp(-(2 * hidden - 1)))
          Standard\assert(math\fabs(net\h[0] - hidden) < 1e-6)
          Standard\assert(math\fabs(out[0] - expected) < 1e-6)
          ml\xtfree(net)
          Standard\puts("hidden = 0.731059; output = 0.613516")
          return: 0
  ```

  Input 2 gives a hidden value of about 0.731059 and output 0.613516. An independent formula checks both values within 10⁻⁶.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.lm3&lang=en&ref=main#line-1)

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

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4140)

  Lambda Layers

  **Call shape [`Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4140):**

  ```lm2
  ml\nnom\Lambda(input_run input_build input_free input_parameters)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TODO: extended to multiple IO layer

  </details>

  **C implementation:** [nnom_lambda.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-35)

  Source: [nnom_lambda.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-34) · [nnom_layers.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-122) · [LMX adapter: ml.lm2:4127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4127)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_777da4b86c1089c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L7234)

  **Call shape [`border`](../../docs/core_catalog/bindings/ml.lm2#L7234):**

  ```lm2
  ml\nnom\border(input_top input_bottom input_left input_right)
  ```

  **C implementation:** [nnom_layers.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-49)

  Source: [nnom_layers.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-32) · [LMX adapter: ml.lm2:7226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7226)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_0a0a3d75f0798008).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L65)

  **LMX example:**

  ```lm2
  ml\afan_neural_network\compute_error(3.0 1.0)
  ```

  Expected result — `2.0`.

  **Call shape [`compute_error`](../../docs/core_catalog/bindings/ml.lm2#L65):**

  ```lm2
  ml\afan_neural_network\compute_error(input_output input_expected_output)
  ```

  **C implementation:** [neural_network.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-141)

  Source: [neural_network.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-56) · [LMX adapter: ml.lm2:59](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_c55981e6d1e00d43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L113)

  Created by afan on 2024/7/6.

  **Call shape [`create_network`](../../docs/core_catalog/bindings/ml.lm2#L113):**

  ```lm2
  ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
  ```

  **C implementation:** [neural_network.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-7)

  Source: [neural_network.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-1) · [neural_network.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-47) · [LMX adapter: ml.lm2:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_f72c89f5c15a80d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L6813)

  simply copy input to output

  **Call shape [`default_run`](../../docs/core_catalog/bindings/ml.lm2#L6813):**

  ```lm2
  ml\nnom\default_run(input_layer)
  ```

  **C implementation:** [nnom_baselayer.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-83)

  Source: [nnom_baselayer.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-82) · [nnom_baselayer.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-33) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_ed2c8d1a532ba749).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L7183)

  **Call shape [`dilation`](../../docs/core_catalog/bindings/ml.lm2#L7183):**

  ```lm2
  ml\nnom\dilation(input_h input_w)
  ```

  **C implementation:** [nnom_layers.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-44)

  Source: [nnom_layers.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-31) · [LMX adapter: ml.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7177)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2a1530d01bb3eea1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L361)

  Runs the feedforward algorithm to calculate the ann's output.

  **Call shape [`genann_run`](../../docs/core_catalog/bindings/ml.lm2#L361):**

  ```lm2
  ml\genann\genann_run(input_ann input_inputs)
  ```

  **C implementation:** [genann.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-213)

  Source: [genann.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-88) · [LMX adapter: ml.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353) · [genann.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-89) · [LMX adapter: ml.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_572c79736224574c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:89 (genann: genann_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-89) · [LMX adapter: ml.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353)

- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L151)

  **Call shape [`initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L151):**

  ```lm2
  ml\afan_neural_network\initialize_weights(input_network input_min input_max)
  ```

  **C implementation:** [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

  Source: [neural_network.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-49) · [LMX adapter: ml.lm2:142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-142) · [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_6a8dea120ad65df6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L4332)

  this function has to be used while assign a io for a layer. because the io needs to know who is its owner.

  **Call shape [`io_init`](../../docs/core_catalog/bindings/ml.lm2#L4332):**

  ```lm2
  ml\nnom\io_init(input_owner_layer input_io)
  ```

  **C implementation:** [nnom_layers.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-61)

  Source: [nnom_layers.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-59) · [nnom_layers.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-40) · [LMX adapter: ml.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4323)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_5b1bb39781799f1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1466)

  **Call shape [`kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1466):**

  ```lm2
  ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
  ```

  **C implementation:** [kann.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-192)

  Source: [kann.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-135) · [LMX adapter: ml.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1457)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_fefcdd6be914f756).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:135 (kann: kann_eval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-135) · [LMX adapter: ml.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1457)

- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1746)

  **Call shape [`kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1746):**

  ```lm2
  ml\kann\kann_eval_out(input_a)
  ```

  **C implementation — source variants:** [kann.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-427) · [kann.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-468)

  Source: [kann.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-136) · [LMX adapter: ml.lm2:1741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1741)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_56a585a92fab5895).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:136 (kann: kann_eval_out)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-136) · [LMX adapter: ml.lm2:1741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1741)

- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L7189)

  **Call shape [`kernel`](../../docs/core_catalog/bindings/ml.lm2#L7189):**

  ```lm2
  ml\nnom\kernel(input_h input_w)
  ```

  **C implementation:** [nnom_layers.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-36)

  Source: [nnom_layers.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-29) · [LMX adapter: ml.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7177)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1556cf05071b30c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4767)

  original implementation this support none bias, the it will perform like a dot. set the `bias=NULL` to work

  **Call shape [`local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4767):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **C implementation:** [nnom_local_q15.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236)

  Source: [nnom_local.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-827) · [LMX adapter: ml.lm2:4749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4749) · [nnom_local.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-830) · [LMX adapter: ml.lm2:4749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4749)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_8afbdfa0d3fbb5bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:830 (nnom: local_fully_connected_mat_q7_vec_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-830) · [LMX adapter: ml.lm2:4749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4749)

- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4781)

  **Call shape [`local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4781):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **C implementation:** [nnom_local_q15.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

  Source: [nnom_local.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-842) · [LMX adapter: ml.lm2:4749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4749) · [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_68d40c0480e847a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:842 (nnom: local_fully_connected_mat_q7_vec_q15_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-842) · [LMX adapter: ml.lm2:4749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4749)

- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5215)

  **Call shape [`local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5215):**

  ```lm2
  ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **C implementation:** [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264)

  Source: [nnom_local.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-363) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198) · [nnom_local.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-367) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_2a6f974d7f1c7032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:363 (nnom: local_fully_connected_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-363) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198)

  <a id="scenario-more_science_quantized_dense_relu"></a>
  **A quantized dense layer and ReLU**

  For input [2,4], use integer weight rows [3,1] and [−3,−1]. A one-bit output shift divides the accumulated sums by 2; ReLU then replaces negative values with zero.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"

  QuantizedDenseRelu:
      return: int
      run:
          [2]int8_t: input := [2, 4]
          [4]int8_t: weights := [3, 1, -3, -1]
          [2]int8_t:
              bias := [0, 0]
              output
          ml\local_fully_connected_q7(@input[0] @weights[0] 2 2 0 1 @bias[0] @output[0] 0)
          Standard\assert(output[0] = 5 && output[1] = -5)
          ml\local_relu_q7(@output[0] 2)
          Standard\assert(output[0] = 5 && output[1] = 0)
          Standard\puts("quantized dense = [5, -5]; ReLU = [5, 0]")
          return: 0
  ```

  The dense layer returns [5,−5], and ReLU leaves [5,0]. This example operates on integer codes without loading a model.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.lm3&lang=en&ref=main#line-1)

- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5229)

  **Call shape [`local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5229):**

  ```lm2
  ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **C implementation:** [nnom_local.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138)

  Source: [nnom_local.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-353) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198) · [nnom_local.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-357) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_befe592940661307).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:353 (nnom: local_fully_connected_q7_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-353) · [LMX adapter: ml.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5198)

- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L6994)

  compile as sequencial model

  **Call shape [`sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L6994):**

  ```lm2
  ml\nnom\sequencial_compile(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a simplified API for compile models with sequencial model only
  this does not require specified Input / Output layers

  </details>

  **C implementation:** [nnom.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-999)

  Source: [nnom.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-997) · [nnom.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-393) · [LMX adapter: ml.lm2:6982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6982)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_faa7662c5e79e3f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:394 (nnom: sequencial_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-394) · [LMX adapter: ml.lm2:6982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6982)

- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7113)

  def call(self, inputs, states, training=None): prev_output = states[0] if nest.is_sequence(states) else states

  **Call shape [`simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7113):**

  ```lm2
  ml\nnom\simple_cell_run(input_cell)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  h = K.dot(inputs, self.kernel)
  h = K.bias_add(h, self.bias)

  h2 = K.dot(prev_output, self.recurrent_kernel)
  output = h + H2
  output = self.activation(output)

  new_state = [output] if nest.is_sequence(states) else output
  return output, new_state

  </details>

  **C implementation:** [nnom_simple_cell.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-115)

  Source: [nnom_simple_cell.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-100) · [nnom_simple_cell.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-79) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc6075cbe9470eea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L7195)

  **Call shape [`stride`](../../docs/core_catalog/bindings/ml.lm2#L7195):**

  ```lm2
  ml\nnom\stride(input_h input_w)
  ```

  <a id="worked-capi_6eac59a1f4032499"></a>
  **LMX example · `stride`**

  Collect the inputs of `stride` in one method description.

  ```lm2
  ReadStride:
      size_t: h w
      return: ml\nnom\nnom_3d_shape_t
      run:
          return: ml\nnom\stride(h w)
  ```

  Calling `run` yields a `nnom_3d_shape_t` value that another method of the same input type can receive.

  **C implementation:** [nnom_layers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-40)

  Source: [nnom_layers.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-30) · [LMX adapter: ml.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7177)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6eac59a1f4032499).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L6956)

  up sampling, or so called unpooling

  **Call shape [`upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L6956):**

  ```lm2
  ml\nnom\upsample_run(input_layer)
  ```

  **C implementation:** [nnom_upsample.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-88)

  Source: [nnom_upsample.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-87) · [nnom_upsample.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-48) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_43c8894fda28ba9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_c55981e6d1e00d43"></a>
#### LMX example · `compute_error`

A network predicted 3 when the expected output was 1. Measure the loss as half the squared difference.

```lm2
PredictionLoss:
    return: double
    run:
        double: prediction := 3.0, target := 1.0
        return: ml\afan_neural_network\compute_error(prediction target)
```

The difference is 2 and half its square is also 2. An exact prediction would give zero loss.

[`compute_error`](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_c55981e6d1e00d43) · [Reference inputs](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L71)

**Practical examples**

- [A neuron with an explicit weight and bias](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#scenario-more_science_linear_neuron)

<a id="family-allocate-4"></a>
### Storage preparation and release

**Arguments:** `m`, `layer`, `network`, `pre` — Model, layer or associated state to shut down and release.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6824)

  method

  **Call shape [`dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6824):**

  ```lm2
  ml\nnom\dense_free(input_layer)
  ```

  <a id="worked-capi_20b4e6c59593f34b"></a>
  **LMX example · `dense_free`**

  Call `dense_free` once and compare the status with the one expected for this case.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\dense_free(layer)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nnom_dense.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-177)

  Source: [nnom_dense.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-50) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_dense.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-51) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_20b4e6c59593f34b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L190)

  **Call shape [`free_network`](../../docs/core_catalog/bindings/ml.lm2#L190):**

  ```lm2
  ml\afan_neural_network\free_network(input_network)
  ```

  **C implementation:** [neural_network.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-188)

  Source: [neural_network.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-48) · [LMX adapter: ml.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_c8c0c1b569cb694b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7003)

  delete model.

  **Call shape [`model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7003):**

  ```lm2
  ml\nnom\model_delete(input_m)
  ```

  **C implementation:** [nnom.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-374)

  Source: [nnom.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-399) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998) · [nnom.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-400) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_4189e7286b35f95d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:400 (nnom: model_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-400) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7009)

  delete callback.

  **Call shape [`model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7009):**

  ```lm2
  ml\nnom\model_delete_callback(input_m)
  ```

  **C implementation:** [nnom.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1086)

  Source: [nnom.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1085) · [nnom.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-408) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1c37a8f442aa98db).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:409 (nnom: model_delete_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-409) · [LMX adapter: ml.lm2:6998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6998)

- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7030)

  free all resources

  **Call shape [`prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7030):**

  ```lm2
  ml\nnom\prediction_delete(input_pre)
  ```

  **C implementation:** [nnom_utils.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-173)

  Source: [nnom_utils.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-63) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024) · [nnom_utils.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-64) · [LMX adapter: ml.lm2:7024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7024)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_212adfbffe9e46c0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="family-data-2"></a>
### Data and serialization

**Arguments:** `network`, `filename` — Network and filename; saving reads the network and loading creates it from the file.

- [`ml\load_network`](../../docs/core_catalog/bindings/ml.lm2#L54)

  **Call shape [`load_network`](../../docs/core_catalog/bindings/ml.lm2#L54):**

  ```lm2
  ml\afan_neural_network\load_network(input_filename)
  ```

  <a id="worked-capi_6dd628d2b2abb103"></a>
  **LMX example · `load_network`**

  Save the address returned by `load_network` and check it before accessing the data.

  ```lm2
  @ml\afan_neural_network\NeuralNetwork: address := ml\afan_neural_network\load_network(filename)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [neural_network.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-231)

  Source: [neural_network.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-58) · [LMX adapter: ml.lm2:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_6dd628d2b2abb103).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L125)

  **Call shape [`save_network`](../../docs/core_catalog/bindings/ml.lm2#L125):**

  ```lm2
  ml\afan_neural_network\save_network(input_network input_filename)
  ```

  **C implementation:** [neural_network.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-201)

  Source: [neural_network.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-57) · [LMX adapter: ml.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_f698e816fb4822c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="family-nn-shape-2"></a>
### Shape transformations

| Arguments | Meaning and use |
| --- | --- |
| `h`, `w`, `c` | Height, width and channels; tensor size is `h × w × c`. |
| `s` | Shape structure whose element count is computed. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L7207)

  properties

  **Call shape [`shape`](../../docs/core_catalog/bindings/ml.lm2#L7207):**

  ```lm2
  ml\nnom\shape(input_h input_w input_c)
  ```

  <a id="worked-capi_273b1942fcbf1f15"></a>
  **LMX example · `shape`**

  Collect the inputs of `shape` in one method description.

  ```lm2
  ReadShape:
      size_t: h w c
      return: ml\nnom\nnom_3d_shape_t
      run:
          return: ml\nnom\shape(h w c)
  ```

  Calling `run` yields a `nnom_3d_shape_t` value that another method of the same input type can receive.

  **C implementation:** [nnom_layers.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-28)

  Source: [nnom_layers.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-27) · [LMX adapter: ml.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7199) · [nnom_layers.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-28) · [LMX adapter: ml.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7199)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_273b1942fcbf1f15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6664)

  nnom_qformat_t qformat(int8_t m, int8_t n);

  **Call shape [`shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6664):**

  ```lm2
  ml\nnom\shape_size(input_s)
  ```

  **C implementation:** [nnom_layers.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-21)

  Source: [nnom_layers.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-33) · [LMX adapter: ml.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6658) · [nnom_layers.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-34) · [LMX adapter: ml.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6658)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc6db9b05e593795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_dc6db9b05e593795"></a>
#### LMX example · `shape_size`

A tensor has height 2, width 3 and four channels. How many values do all its pixels require?

```lm2
ImageElements:
    @ml\nnom\nnom_3d_shape_t: shape
    return: size_t
    run:
        return: ml\nnom\shape_size(shape)
```

The product 2 × 3 × 4 gives 24 elements. Byte capacity also depends on the size of each value.

[`shape_size`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_dc6db9b05e593795) · [Reference inputs](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L54) · [Call check](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L68)

**Practical examples**

- [A quantized dense layer and ReLU](../../docs/core_catalog/bindings/help/nnom_nnom.md#scenario-more_science_quantized_dense_relu)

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

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L165)

  **Call shape [`backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L165):**

  ```lm2
  ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
  ```

  **C implementation:** [neural_network.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-160)

  Source: [neural_network.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-51) · [LMX adapter: ml.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-156)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_e56fc63f281e8470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L180)

  **Call shape [`compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L180):**

  ```lm2
  ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
  ```

  **C implementation:** [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

  Source: [neural_network.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-54) · [LMX adapter: ml.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-170) · [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_4c5c719b086d7fe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L96)

  **Call shape [`compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L96):**

  ```lm2
  ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
  ```

  <a id="worked-capi_abaccd0c59cda47f"></a>
  **LMX example · `compute_loss_derivative`**

  Measure how far the result of `compute_loss_derivative` lies from `reference`.

  ```lm2
  double:
      observed := ml\afan_neural_network\compute_loss_derivative(output expected_output loss_function)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [neural_network.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-127)

  Source: [neural_network.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-55) · [LMX adapter: ml.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#method-capi_abaccd0c59cda47f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L376)

  Does a single backprop update.

  **Call shape [`genann_train`](../../docs/core_catalog/bindings/ml.lm2#L376):**

  ```lm2
  ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
  ```

  **C implementation:** [genann.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-291)

  Source: [genann.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-91) · [LMX adapter: ml.lm2:366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366) · [genann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-92) · [LMX adapter: ml.lm2:366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_eccad1895adfca02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:92 (genann: genann_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-92) · [LMX adapter: ml.lm2:366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366)

  <a id="scenario-genann-one-learning-step"></a>
  **One learning step for a linear neuron**

  Create a neuron with one input, one output, and no hidden layers. Linear activation returns the weighted sum unchanged. Start with zero weights and train once on x=2, y=4 with learning rate 0.1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/genann.lm2"

  GenannOneLearningStep:
      return: int
      run:
          @ml\genann\genann: network := ml\genann_init(1 0 0 1)
          Standard\assert(network != 0)
          GenannNative\useLinearOutput(network)
          network\weight[0] := 0.0
          network\weight[1] := 0.0
          [1]double:
              input := [2.0]
              desired := [4.0]
          @double: prediction := ml\genann_run(network @input[0])
          double: before := prediction[0]
          ml\genann_train(network @input[0] @desired[0] 0.1)
          prediction := ml\genann_run(network @input[0])
          double: after := prediction[0]
          Standard\assert(before = 0.0)
          Standard\assert(math\fabs(after - 2.0) < 1e-12)
          Standard\assert(math\fabs(desired[0] - after) < math\fabs(desired[0] - before))
          ml\genann_free(network)
          Standard\puts("prediction: 0 -> 2; absolute error: 4 -> 2")
          return: 0
  ```

  The output changes from 0 to 2 after one update, reducing absolute error from 4 to 2. Explicit weights make the result independent of random initialization; the network is freed after checking.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.lm3&lang=en&ref=main#line-1)

- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1310)

  **Call shape [`kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1310):**

  ```lm2
  ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  **C implementation:** [kann.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-944)

  Source: [kann.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-234) · [LMX adapter: ml.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1292)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a12f82b2fd77319c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:234 (kann: kann_train_fnn1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-234) · [LMX adapter: ml.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1292)

- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1335)

  operations on network with a single input node and a single output node

  **Call shape [`kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1335):**

  ```lm2
  ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *************************************************************
  ** @@XY: simpler API for network with a single input/output ***
  **************************************************************

  </details>

  **C implementation:** [kann.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-854)

  Source: [kann.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-850) · [kann.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-232) · [LMX adapter: ml.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_768441b83edb91f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:233 (kann: kann_train_fnn1b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-233) · [LMX adapter: ml.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1315)

- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7723)

  **Call shape [`xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7723):**

  ```lm2
  ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
  ```

  **C implementation:** [Tinn.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-104)

  Source: [Tinn.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-30) · [LMX adapter: ml.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7713)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_4fb2d4d5251fa733).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:30 (tinn: xttrain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-30) · [LMX adapter: ml.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7713)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### LMX example · `xttrain`

Use a Tinn network with one input, one hidden neuron and one output. Set weights and biases to zero, input to 0 and target to 0.5. A zero learning rate keeps the weights fixed.

```lm2
FixedPrediction:
    ml\tinn\Tinn: network
    const: @float: inputValues
    const: @float: target
    return: float
    run:
        float: rate := 0.0
        return: ml\tinn\xttrain(network inputValues target rate)
```

The prediction is 0.5 and the resulting loss is zero.

[`xttrain`](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_4fb2d4d5251fa733) · [Reference inputs](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L74) · [Call check](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L97)

**Practical examples**

- [Two successive sigmoid neurons](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#scenario-more_science_two_stage_sigmoid)

<a id="family-graph"></a>
### Building a computation graph

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `w` | Input graph nodes, including operands and weights. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Operand/axis counts and dimensions, graph node/root counts or batch size, according to the constructor. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Strides, window sizes and boundary padding for spatial operations. |
| `v` | Leaf-node data array; its size follows the specified shape. |
| `fp` | Graph-serialization stream. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1589)

  f(x) = 1 - x

  **Call shape [`kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1589):**

  ```lm2
  ml\kann\kad_1minus(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-121) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-180) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_493263fca773885a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:180 (kann: kad_1minus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-180) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1671)

  operators taking two operands

  **Call shape [`kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1671):**

  ```lm2
  ml\kann\kad_add(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-102) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-147) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664) · [kautodiff.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-148) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_80dab22db0aeaf31).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:148 (kann: kad_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-148) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L752)

  operators taking an indefinite number of operands (e.g. pooling)

  **Call shape [`kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L752):**

  ```lm2
  ml\kann\kad_avg(input_n input_x)
  ```

  **C implementation:** [kautodiff.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-240)

  Source: [kautodiff.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-187) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744) · [kautodiff.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-188) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_6fc5b2ad9b567664).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:188 (kann: kad_avg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-188) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1171)

  1D average pooling

  **Call shape [`kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1171):**

  ```lm2
  ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
  ```

  **C implementation:** [kautodiff.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-216)

  Source: [kautodiff.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-169) · [LMX adapter: ml.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_0d27fe4c69897794).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:169 (kann: kad_avg1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-169) · [LMX adapter: ml.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1678)

  binary cross-entropy for (0,1)

  **Call shape [`kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1678):**

  ```lm2
  ml\kann\kad_ce_bin(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-108) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-158) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1f4d7d8662a7a2f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:158 (kann: kad_ce_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-158) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1685)

  binary cross-entropy for (-1,1)

  **Call shape [`kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1685):**

  ```lm2
  ml\kann\kad_ce_bin_neg(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-109) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-159) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d1db985db8c3b958).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:159 (kann: kad_ce_bin_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-159) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1692)

  multi-class cross-entropy; x is the preidction and y is the truth

  **Call shape [`kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1692):**

  ```lm2
  ml\kann\kad_ce_multi(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-107) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-157) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_a3b11324a4cc9e7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:157 (kann: kad_ce_multi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-157) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1579)

  **Call shape [`kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1579):**

  ```lm2
  ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
  ```

  **C implementation:** [kautodiff.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-125)

  Source: [kautodiff.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-160) · [LMX adapter: ml.lm2:1572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1572)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9d3550c78423a741).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:160 (kann: kad_ce_multi_weighted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-160) · [LMX adapter: ml.lm2:1572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1572)

- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L794)

  **Call shape [`kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L794):**

  ```lm2
  ml\kann\kad_check_grad(input_n input_a input_from)
  ```

  **C implementation:** [kautodiff.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2407)

  Source: [kautodiff.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-224) · [LMX adapter: ml.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_aae615381212e700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:224 (kann: kad_check_grad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-224) · [LMX adapter: ml.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L830)

  **Call shape [`kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L830):**

  ```lm2
  ml\kann\kad_clone(input_n input_v input_batch_size)
  ```

  **C implementation:** [kautodiff.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-698)

  Source: [kautodiff.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-140) · [LMX adapter: ml.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-820)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1c6ca95c37cb29f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:140 (kann: kad_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-140) · [LMX adapter: ml.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-820)

- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1699)

  f(x,y) = x * y^T (column-wise matrix product; i.e. y is transposed)

  **Call shape [`kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1699):**

  ```lm2
  ml\kann\kad_cmul(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-105) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-153) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_95a3f31afcb314b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:153 (kann: kad_cmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-153) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_compile`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c)

  an alternative API to above

  **Call form `kad_compile`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-481)

  Source: [kautodiff.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-100) · [LMX description: kann_kann.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:100 (kann: kad_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-100) · [LMX description: kann_kann.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-60)

- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L976)

  Compile/linearize a computational graph

  **Result:** list of nodes, of size *n_node

  **Call shape [`kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L976):**

  ```lm2
  ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  IMPORTANT: kad_node_t::tmp MUST BE set to zero before calling this function

  </details>

  **C implementation:** [kautodiff.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-432)

  Source: [kautodiff.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-431) · [kautodiff.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-89) · [LMX adapter: ml.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_edcf4e1e498559b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:98 (kann: kad_compile_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-98) · [LMX adapter: ml.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-965)

- [`ml\kad_const`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd)

  a constant; no gradients computed; not unrolled

  **Call form `kad_const`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-43)

  Source: [kautodiff.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-144) · [LMX description: kann_kann.lmx:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:144 (kann: kad_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-144) · [LMX description: kann_kann.lmx:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-64)

- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1268)

  1D convolution with weight flipped

  **Call shape [`kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1268):**

  ```lm2
  ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
  ```

  **C implementation:** [kautodiff.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-194)

  Source: [kautodiff.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-167) · [LMX adapter: ml.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1257)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7b3d5a05d701bded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:167 (kann: kad_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-167) · [LMX adapter: ml.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1257)

- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1287)

  2D convolution with weight matrix flipped

  **Call shape [`kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1287):**

  ```lm2
  ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **C implementation:** [kautodiff.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-163)

  Source: [kautodiff.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-165) · [LMX adapter: ml.lm2:1273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1273)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8a9b2a5916660091).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:165 (kann: kad_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-165) · [LMX adapter: ml.lm2:1273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1273)

- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L722)

  deallocate a compiled/linearized graph

  **Call shape [`kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L722):**

  ```lm2
  ml\kann\kad_delete(input_n input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *********************************
  Miscellaneous on compiled graphs *
  **********************************

  </details>

  **C implementation:** [kautodiff.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-500)

  Source: [kautodiff.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-496) · [kautodiff.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-101) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7acc2c90845727a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:101 (kann: kad_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-101) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1524)

  **Call shape [`kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1524):**

  ```lm2
  ml\kann\kad_drand(input_d)
  ```

  **C implementation:** [kautodiff.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1036)

  Source: [kautodiff.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-217) · [LMX adapter: ml.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_183edfa08931b8ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:217 (kann: kad_drand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-217) · [LMX adapter: ml.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1529)

  **Call shape [`kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1529):**

  ```lm2
  ml\kann\kad_drand_normal(input_d)
  ```

  **C implementation:** [kautodiff.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1043)

  Source: [kautodiff.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-218) · [LMX adapter: ml.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8ed8aa4bf8d2484a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:218 (kann: kad_drand_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-218) · [LMX adapter: ml.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1660)

  dropout at rate r

  **Call shape [`kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1660):**

  ```lm2
  ml\kann\kad_dropout(input_x input_r)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******* Sampling related *********

  </details>

  **C implementation:** [kautodiff.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-275)

  Source: [kautodiff.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-273) · [kautodiff.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-171) · [LMX adapter: ml.lm2:1653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1653)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8e7c0206ace0253f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:171 (kann: kad_dropout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-171) · [LMX adapter: ml.lm2:1653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1653)

- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L782)

  Compute the value at a node

  **Result:** a pointer to the value (pointing to kad_node_t::x, so don't call
  free() on it!)

  **Call shape [`kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L782):**

  ```lm2
  ml\kann\kad_eval_at(input_n input_a input_from)
  ```

  **C implementation:** [kautodiff.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-564)

  Source: [kautodiff.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-103) · [LMX adapter: ml.lm2:771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771) · [kautodiff.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-113) · [LMX adapter: ml.lm2:771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_c064cb719c5aec17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:113 (kann: kad_eval_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-113) · [LMX adapter: ml.lm2:771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771)

- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L728)

  **Call shape [`kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L728):**

  ```lm2
  ml\kann\kad_eval_marked(input_n input_a)
  ```

  **C implementation:** [kautodiff.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-554)

  Source: [kautodiff.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-115) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_537e70060657cbbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:115 (kann: kad_eval_marked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-115) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1595)

  f(x) = exp(x)

  **Call shape [`kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1595):**

  ```lm2
  ml\kann\kad_exp(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-115) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-181) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e09e074b7201c279).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:181 (kann: kad_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-181) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_feed`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e)

  an input/output; no gradients computed; unrolled

  **Call form `kad_feed`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-51)

  Source: [kautodiff.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-145) · [LMX description: kann_kann.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:145 (kann: kad_feed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-145) · [LMX description: kann_kann.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-76)

- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L802)

  Compute gradient

  **Call shape [`kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L802):**

  ```lm2
  ml\kann\kad_grad(input_n input_a input_from)
  ```

  **C implementation:** [kautodiff.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-573)

  Source: [kautodiff.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-118) · [LMX adapter: ml.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786) · [kautodiff.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-125) · [LMX adapter: ml.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bf54fd4d9e028445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:125 (kann: kad_grad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-125) · [LMX adapter: ml.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

  <a id="scenario-more_science_square_gradient"></a>
  **A derivative from a computation graph**

  Create variable x=3 and the graph y=x·x. A forward pass evaluates the value; a backward pass accumulates the derivative with respect to the input variable.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/kann_kann.lm2"

  SquareGradient:
      return: int
      run:
          @ml\kann\kad_node_t: x := ml\kann_new_scalar(KannNative\variableFlag() 3)
          Standard\assert(x != 0)
          float: gradient := 0
          x\g := @gradient
          @ml\kann\kad_node_t: y := ml\kad_mul(x x)
          [1]@ml\kann\kad_node_t: roots := [y]
          int: count
          @@ml\kann\kad_node_t: graph := ml\kad_compile_array(@count 1 @roots[0])
          Standard\assert(graph != 0)
          const: @float: value := ml\kad_eval_at(count graph count - 1)
          Standard\assert(value[0] = 9)
          ml\kad_grad(count graph count - 1)
          Standard\assert(x\g[0] = 6)
          Standard\free(x\x)
          ml\kad_delete(count graph)
          Standard\puts("y = 9; dy/dx = 6")
          return: 0
  ```

  The results are y=9 and dy/dx=6. Free the external node’s value separately; its gradient remains in a local variable until the graph is deleted.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.lm3&lang=en&ref=main#line-1)

- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1558)

  **Call shape [`kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1558):**

  ```lm2
  ml\kann\kad_len(input_p)
  ```

  **Implementation in header:** [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)

  Source: [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7ad113e4ebee4519).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:239 (kann: kad_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)

- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L900)

  **Call shape [`kad_load`](../../docs/core_catalog/bindings/ml.lm2#L900):**

  ```lm2
  ml\kann\kad_load(input_fp input__n_node)
  ```

  **C implementation:** [kautodiff.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-654)

  Source: [kautodiff.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-211) · [LMX adapter: ml.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-893)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1e57c1dc4f7e1a5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:211 (kann: kad_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-211) · [LMX adapter: ml.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-893)

- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1601)

  f(x) = log(x)

  **Call shape [`kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1601):**

  ```lm2
  ml\kann\kad_log(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-114) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-182) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_72358cb238599186).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:182 (kann: kad_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-182) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1181)

  1D max pooling

  **Call shape [`kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1181):**

  ```lm2
  ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
  ```

  **C implementation:** [kautodiff.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-205)

  Source: [kautodiff.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-168) · [LMX adapter: ml.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_555b84f912adce3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:168 (kann: kad_max1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-168) · [LMX adapter: ml.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1217)

  2D max pooling

  **Call shape [`kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1217):**

  ```lm2
  ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **C implementation:** [kautodiff.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-174)

  Source: [kautodiff.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-166) · [LMX adapter: ml.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1202)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b7b6ab957e334eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:166 (kann: kad_max2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-166) · [LMX adapter: ml.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1202)

- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1713)

  loss functions; output scalar

  **Call shape [`kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1713):**

  ```lm2
  ml\kann\kad_mse(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-110) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-155) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664) · [kautodiff.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-156) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_397d0229a9f7e297).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:156 (kann: kad_mse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-156) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1720)

  f(x,y) = x * y (generalized element-wise product)

  **Call shape [`kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1720):**

  ```lm2
  ml\kann\kad_mul(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-104) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-150) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_ce1f500ab4ff820d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:150 (kann: kad_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-150) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L711)

  **Call shape [`kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L711):**

  ```lm2
  ml\kann\kad_n_pivots(input_n_v input_v)
  ```

  **C implementation:** [kautodiff.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-785)

  Source: [kautodiff.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-138) · [LMX adapter: ml.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-704)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b3accdba75eb3d12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:138 (kann: kad_n_pivots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-138) · [LMX adapter: ml.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-704)

- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L888)

  **Call shape [`kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L888):**

  ```lm2
  ml\kann\kad_print_graph(input_fp input_n input_v)
  ```

  **C implementation:** [kautodiff.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2369)

  Source: [kautodiff.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-223) · [LMX adapter: ml.lm2:880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-880)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_dccb406a03bf0fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:223 (kann: kad_print_graph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-223) · [LMX adapter: ml.lm2:880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-880)

- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1538)

  **Call shape [`kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1538):**

  ```lm2
  ml\kann\kad_rand(input_d)
  ```

  **C implementation:** [kautodiff.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1034)

  Source: [kautodiff.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-216) · [LMX adapter: ml.lm2:1533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1533)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_54617fea29b749fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:216 (kann: kad_rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-216) · [LMX adapter: ml.lm2:1533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1533)

- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1607)

  f(x) = max{0,x} (element-wise rectifier, aka ReLU)

  **Call shape [`kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1607):**

  ```lm2
  ml\kann\kad_relu(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-120) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-178) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e3ace1753ea180a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: kautodiff.h:178 (kann: kad_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-178) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1102)

  **Call shape [`kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1102):**

  ```lm2
  ml\kann\kad_reverse(input_x input_axis)
  ```

  **C implementation:** [kautodiff.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-346)

  Source: [kautodiff.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-202) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_533806aa41edf27e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:202 (kann: kad_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-202) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1506)

  random number generator

  **Call shape [`kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1506):**

  ```lm2
  ml\kann\kad_rng()
  ```

  **C implementation:** [kautodiff.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1025)

  Source: [kautodiff.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-213) · [LMX adapter: ml.lm2:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500) · [kautodiff.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-214) · [LMX adapter: ml.lm2:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7ebca89b3babe0f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:214 (kann: kad_rng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-214) · [LMX adapter: ml.lm2:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500)

- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1613)

  f(x) = x * r, where r is drawn from a standard normal distribution

  **Call shape [`kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1613):**

  ```lm2
  ml\kann\kad_sample_normal(input_x)
  ```

  **C implementation:** [kautodiff.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-283)

  Source: [kautodiff.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-172) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b54805fbdc7aaa3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:172 (kann: kad_sample_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-172) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L876)

  graph I/O

  **Call shape [`kad_save`](../../docs/core_catalog/bindings/ml.lm2#L876):**

  ```lm2
  ml\kann\kad_save(input_fp input_n_node input_node)
  ```

  **C implementation:** [kautodiff.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-644)

  Source: [kautodiff.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-209) · [LMX adapter: ml.lm2:866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866) · [kautodiff.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-210) · [LMX adapter: ml.lm2:866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8ca04975c53f90b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:210 (kann: kad_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-210) · [LMX adapter: ml.lm2:866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866)

- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L654)

  **Call shape [`kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L654):**

  ```lm2
  ml\kann\kad_saxpy(input_n input_a input_x input_y)
  ```

  **C implementation:** [kautodiff.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-941)

  Source: [kautodiff.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-219) · [LMX adapter: ml.lm2:644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-644)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_f5acc2ba3448dc12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:219 (kann: kad_saxpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-219) · [LMX adapter: ml.lm2:644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-644)

- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L844)

  f(x_1,...,x_n;i) = x_i (select pooling; -1 for the last)

  **Call shape [`kad_select`](../../docs/core_catalog/bindings/ml.lm2#L844):**

  ```lm2
  ml\kann\kad_select(input_n input_x input_which)
  ```

  **C implementation:** [kautodiff.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-244)

  Source: [kautodiff.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-191) · [LMX adapter: ml.lm2:834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-834)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9edc40f460c113ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:191 (kann: kad_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-191) · [LMX adapter: ml.lm2:834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-834)

- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1619)

  f(x) = 1/(1+exp(-x)) (element-wise sigmoid)

  **Call shape [`kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1619):**

  ```lm2
  ml\kann\kad_sigm(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-118) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-176) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_eef0bca8b0e898ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:176 (kann: kad_sigm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-176) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1625)

  f(x) = sin(x)

  **Call shape [`kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1625):**

  ```lm2
  ml\kann\kad_sin(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-116) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-183) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd040247e2c7073a).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:183 (kann: kad_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-183) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L692)

  total size of all constants

  **Call shape [`kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L692):**

  ```lm2
  ml\kann\kad_size_const(input_n input_v)
  ```

  **C implementation:** [kautodiff.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-522)

  Source: [kautodiff.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-207) · [LMX adapter: ml.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_487e691987a71e0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:207 (kann: kad_size_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-207) · [LMX adapter: ml.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L699)

  miscellaneous operations on a compiled graph

  **Call shape [`kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L699):**

  ```lm2
  ml\kann\kad_size_var(input_n input_v)
  ```

  <a id="worked-capi_227a6b14a1d4413d"></a>
  **LMX example · `kad_size_var`**

  Compare the result of `kad_size_var` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := ml\kann\kad_size_var(n v), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [kautodiff.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-513)

  Source: [kautodiff.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-205) · [LMX adapter: ml.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684) · [kautodiff.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-206) · [LMX adapter: ml.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_227a6b14a1d4413d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:206 (kann: kad_size_var)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-206) · [LMX adapter: ml.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1637)

  operators taking one operand

  **Call shape [`kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1637):**

  ```lm2
  ml\kann\kad_square(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-117) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-174) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583) · [kautodiff.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-175) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_9124310967e14942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:175 (kann: kad_square)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-175) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L923)

  **Call shape [`kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L923):**

  ```lm2
  ml\kann\kad_srand(input_d input_seed)
  ```

  **C implementation:** [kautodiff.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1017)

  Source: [kautodiff.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-215) · [LMX adapter: ml.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-917)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_851fa6042ed5b2f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:215 (kann: kad_srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-215) · [LMX adapter: ml.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-917)

- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L766)

  f(x_1,...,x_n) = [x_1,...,x_n] (stack pooling)

  **Call shape [`kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L766):**

  ```lm2
  ml\kann\kad_stack(input_n input_x)
  ```

  **C implementation:** [kautodiff.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-242)

  Source: [kautodiff.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-190) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d2bdf71a24b82150).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:190 (kann: kad_stack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-190) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1643)

  layer normalization; applied to the last dimension

  **Call shape [`kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1643):**

  ```lm2
  ml\kann\kad_stdnorm(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-123) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-185) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_6b5aa5f227feafa6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:185 (kann: kad_stdnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-185) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1727)

  f(x,y) = x - y (generalized element-wise subtraction)

  **Call shape [`kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1727):**

  ```lm2
  ml\kann\kad_sub(input_x input_y)
  ```

  **Macro-generated implementation:** [kautodiff.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-103) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-149) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1bba56aa1b23597c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:149 (kann: kad_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-149) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L740)

  manually (as a hyperparameter) choose one input, default to 0

  **Call shape [`kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L740):**

  ```lm2
  ml\kann\kad_switch(input_n input_p)
  ```

  **C implementation:** [kautodiff.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-357)

  Source: [kautodiff.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-203) · [LMX adapter: ml.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-732)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d11d46cdc06bf60e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:203 (kann: kad_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-203) · [LMX adapter: ml.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-732)

- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L816)

  **Call shape [`kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L816):**

  ```lm2
  ml\kann\kad_sync_dim(input_n input_v input_batch_size)
  ```

  **C implementation:** [kautodiff.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-401)

  Source: [kautodiff.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-116) · [LMX adapter: ml.lm2:806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bbe56b2d98652970).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:116 (kann: kad_sync_dim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-116) · [LMX adapter: ml.lm2:806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-806)

- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1649)

  f(x) = (1-exp(-2x)) / (1+exp(-2x)) (element-wise tanh)

  **Call shape [`kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1649):**

  ```lm2
  ml\kann\kad_tanh(input_x)
  ```

  **Macro-generated implementation:** [kautodiff.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-119) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-177) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_93e5cb805bbdc6a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:177 (kann: kad_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-177) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1514)

  debugging routines

  **Call shape [`kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1514):**

  ```lm2
  ml\kann\kad_trap_fe()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***********************
  ** Debugging routines ***
  ************************

  </details>

  **C implementation:** [kautodiff.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2362)

  Source: [kautodiff.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2358) · [kautodiff.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-221) · [LMX adapter: ml.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1509)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_19befc21ee3d9778).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:222 (kann: kad_trap_fe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-222) · [LMX adapter: ml.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1509)

- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L861)

  Unroll a recurrent computation graph

  **Result:** list of nodes in the unrolled graph

  **Call shape [`kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L861):**

  ```lm2
  ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
  ```

  **C implementation:** [kautodiff.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-793)

  Source: [kautodiff.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-127) · [LMX adapter: ml.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849) · [kautodiff.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-137) · [LMX adapter: ml.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_d66a0ee11268cb80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:137 (kann: kad_unroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-137) · [LMX adapter: ml.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849)

- [`ml\kad_var`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f)

  define a variable, a constant or a feed (placeholder in TensorFlow)

  **Call form `kad_var`:** variadic arguments require a finite typed specialization

  **C implementation:** [kautodiff.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-59)

  Source: [kautodiff.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-142) · [LMX description: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125) · [kautodiff.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-143) · [LMX description: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:143 (kann: kad_var)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-143) · [LMX description: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125)

<a id="example-capi_7ad113e4ebee4519"></a>
#### LMX example · `kad_len`

A computation node holds a matrix of two rows and three values per row. Find its flattened length.

```lm2
NodeElements:
    const: @ml\kann\kad_node_t: node
    return: int
    run:
        return: ml\kann\kad_len(node)
```

Multiplying the dimensions gives 6, the number of values needed in a flat buffer.

[`kad_len`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7ad113e4ebee4519) · [Reference inputs](../../docs/core_catalog/bindings/kann_kann.help.lm2#L56) · [Call check](../../docs/core_catalog/bindings/kann_kann.help.lm2#L70)

**Practical examples**

- [A derivative from a computation graph](../../docs/core_catalog/bindings/help/kann_kann.md#scenario-more_science_square_gradient)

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

  Source: [kautodiff.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-199) · [LMX description: kann_kann.lmx:62](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e381295b3ef30304).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:199 (kann: kad_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-199) · [LMX description: kann_kann.lmx:62](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-62)

- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L668)

  the array version of concat

  **Call shape [`kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L668):**

  ```lm2
  ml\kann\kad_concat_array(input_axis input_n input_p)
  ```

  <a id="worked-capi_4f0228f3ef56b3f1"></a>
  **LMX example · `kad_concat_array`**

  Save the address returned by `kad_concat_array` and check it before accessing the data.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_concat_array(axis n p)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [kautodiff.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-306)

  Source: [kautodiff.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-200) · [LMX adapter: ml.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-659)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4f0228f3ef56b3f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:200 (kann: kad_concat_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-200) · [LMX adapter: ml.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-659)

- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1252)

  reshape; similar behavior to TensorFlow's reshape()

  **Call shape [`kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1252):**

  ```lm2
  ml\kann\kad_reshape(input_x input_n_d input_d)
  ```

  **C implementation:** [kautodiff.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-333)

  Source: [kautodiff.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-201) · [LMX adapter: ml.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1242)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4073921fff24b830).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:201 (kann: kad_reshape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-201) · [LMX adapter: ml.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1242)

- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1156)

  special operators

  **Call shape [`kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1156):**

  ```lm2
  ml\kann\kad_slice(input_x input_axis input_start input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******* Miscellaneous *********

  </details>

  **C implementation:** [kautodiff.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-293)

  Source: [kautodiff.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-291) · [kautodiff.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-197) · [LMX adapter: ml.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_dd6ecbf6637bcea5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:198 (kann: kad_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-198) · [LMX adapter: ml.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1146)

<a id="family-nn-matrix"></a>
### Matrix products

**Arguments:** `x`, `y` — Two matrix nodes; inner product dimensions must agree, and the result is a new graph node.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1706)

  f(x,y) = x * y (general matrix product)

  **Call shape [`kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1706):**

  ```lm2
  ml\kann\kad_matmul(input_x input_y)
  ```

  <a id="worked-capi_16dff0fed62da5a2"></a>
  **LMX example · `kad_matmul`**

  Save the address returned by `kad_matmul` and check it before accessing the data.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_matmul(x y)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Macro-generated implementation:** [kautodiff.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-106) · [macro body: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

  Source: [kautodiff.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-152) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_16dff0fed62da5a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:152 (kann: kad_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-152) · [LMX adapter: ml.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

<a id="family-nn-reduce"></a>
### Axis reductions

| Arguments | Meaning and use |
| --- | --- |
| `x`, `axis` | Input node and axis for summation or averaging. |
| `n` | For `kad_max`, number of nodes in array `x` over which the maximum is taken. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L759)

  f(x_1,...,x_n) = max{x_1,...,x_n} (max pooling)

  **Call shape [`kad_max`](../../docs/core_catalog/bindings/ml.lm2#L759):**

  ```lm2
  ml\kann\kad_max(input_n input_x)
  ```

  <a id="worked-capi_817b4b6b9a439cb7"></a>
  **LMX example · `kad_max`**

  Save the address returned by `kad_max` and check it before accessing the data.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_max(n x)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [kautodiff.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-241)

  Source: [kautodiff.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-189) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_817b4b6b9a439cb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:189 (kann: kad_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-189) · [LMX adapter: ml.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1089)

  tf.reduce_mean(x, axis)

  **Call shape [`kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1089):**

  ```lm2
  ml\kann\kad_reduce_mean(input_x input_axis)
  ```

  **C implementation:** [kautodiff.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-271)

  Source: [kautodiff.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-195) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b47aaf864360e49c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:195 (kann: kad_reduce_mean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-195) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1096)

  dimension reduction

  **Call shape [`kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1096):**

  ```lm2
  ml\kann\kad_reduce_sum(input_x input_axis)
  ```

  **C implementation:** [kautodiff.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-270)

  Source: [kautodiff.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-193) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081) · [kautodiff.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-194) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_5fdf576e49f0284d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:194 (kann: kad_reduce_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-194) · [LMX adapter: ml.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

<a id="family-nn-normalize-2"></a>
### Normalization

**Arguments:** `x` — Input softmax node; normalization uses the last dimension of its shape.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1631)

  f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

  **Call shape [`kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1631):**

  ```lm2
  ml\kann\kad_softmax(input_x)
  ```

  <a id="worked-capi_fb101f6e5bfe5032"></a>
  **LMX example · `kad_softmax`**

  Save the address returned by `kad_softmax` and check it before accessing the data.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_softmax(x)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Macro-generated implementation:** [kautodiff.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-122) · [macro body: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

  Source: [kautodiff.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-179) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_fb101f6e5bfe5032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:179 (kann: kad_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-179) · [LMX adapter: ml.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

<a id="family-nn-pointwise-6"></a>
### Element-wise operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Network, cost-node label and whether to compute gradients as well. |
| `x`, `y`, `n` | Input/target arrays containing n examples for network cost evaluation. |
| `g`, `thres` | Array of n gradients and the norm-clipping threshold. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1374)

  Compute the cost and optionally gradients

  **Result:** cost

  **Call shape [`kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1374):**

  ```lm2
  ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
  ```

  <a id="worked-capi_1fe190d17f88d382"></a>
  **LMX example · `kann_cost`**

  Measure how far the result of `kann_cost` lies from `reference`.

  ```lm2
  float:
      observed := ml\kann\kann_cost(a cost_label cal_grad)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation — source variants:** [kann.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-375) · [kann.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-467)

  Source: [kann.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-124) · [LMX adapter: ml.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364) · [kann.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-133) · [LMX adapter: ml.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1fe190d17f88d382).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:133 (kann: kann_cost)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-133) · [LMX adapter: ml.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364)

- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1413)

  **Call shape [`kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1413):**

  ```lm2
  ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
  ```

  **C implementation:** [kann.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-949)

  Source: [kann.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-235) · [LMX adapter: ml.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bff9290feda377d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:235 (kann: kann_cost_fnn1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-235) · [LMX adapter: ml.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1403)

- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L618)

  **Call shape [`kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L618):**

  ```lm2
  ml\kann\kann_grad_clip(input_thres input_n input_g)
  ```

  **C implementation:** [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

  Source: [kann.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-204) · [LMX adapter: ml.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-609) · [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bbe4ad8e3bc846f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:204 (kann: kann_grad_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-204) · [LMX adapter: ml.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-609)

<a id="family-layer-3"></a>
### Layers and model execution

**Arguments:** `t`, `n_out`, `cost_type` — Output-layer input node, output width and loss-function type.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1141)

  **Call shape [`kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1141):**

  ```lm2
  ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
  ```

  <a id="worked-capi_b375eb2557b3da84"></a>
  **LMX example · `kann_layer_cost`**

  Save the address returned by `kann_layer_cost` and check it before accessing the data.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kann_layer_cost(t n_out cost_type)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [kann.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-763)

  Source: [kann.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-216) · [LMX adapter: ml.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1133)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b375eb2557b3da84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:216 (kann: kann_layer_cost)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-216) · [LMX adapter: ml.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1133)

<a id="purpose-utilities"></a>
## Parameters and support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `ann`, `config` | Network/configuration for settings and property queries. |
| `ext_flag`, `ext_label` | Role flags and external-node label for locating graph inputs/outputs. |
| `src`, `des`, `size`, `base` | Copy source/destination and size; `base` is the storage region base. |
| `n_threads`, `max_batch_size` | Execution thread count and maximum batch size. |
| `h0`, `h`, `decay`, `g` | Previous state/accumulator, decay coefficient and gradients in training helpers. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L5874)

  padding, cropping, upsample

  **Call shape [`UpSample`](../../docs/core_catalog/bindings/ml.lm2#L5874):**

  ```lm2
  ml\nnom\UpSample(input_kernel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  up sampling layer

  </details>

  **C implementation:** [nnom_upsample.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-31)

  Source: [nnom_upsample.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-30) · [nnom_layers.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-85) · [LMX adapter: ml.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5868)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_26eaaf041b5be505).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L424)

  Sets weights randomly. Called by init.

  **Call shape [`genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L424):**

  ```lm2
  ml\genann\genann_randomize(input_ann)
  ```

  **C implementation:** [genann.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-197)

  Source: [genann.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-79) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413) · [genann.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-80) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

  [Full method reference](../../docs/core_catalog/bindings/help/genann_genann.md#method-capi_2b9e20c496f495a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:80 (genann: genann_randomize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-80) · [LMX adapter: ml.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L639)

  RMSprop update

  **Call shape [`kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L639):**

  ```lm2
  ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ************************
  ** @@MIN: minimization ***
  *************************

  </details>

  **C implementation — source variants:** [kann.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-802) · [kann.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-826)

  Source: [kann.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-795) · [kann.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-190) · [LMX adapter: ml.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-623)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_08c8ddbefc4d01b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:201 (kann: kann_RMSprop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-201) · [LMX adapter: ml.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-623)

- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1425)

  **Call shape [`kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1425):**

  ```lm2
  ml\kann\kann_apply1(input_a input_x)
  ```

  **C implementation:** [kann.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-989)

  Source: [kann.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-237) · [LMX adapter: ml.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1418)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_b195ba9b508e75b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:237 (kann: kann_apply1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-237) · [LMX adapter: ml.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1418)

- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1440)

  **Call shape [`kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1440):**

  ```lm2
  ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
  ```

  **C implementation:** [kann.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-978)

  Source: [kann.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-236) · [LMX adapter: ml.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1430)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e213f6a3d82e06a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:236 (kann: kann_apply1_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-236) · [LMX adapter: ml.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1430)

- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L935)

  **Call shape [`kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L935):**

  ```lm2
  ml\kann\kann_class_error(input_ann input_base)
  ```

  **C implementation — source variants:** [kann.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-442) · [kann.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-469)

  Source: [kann.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-137) · [LMX adapter: ml.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-928)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_20ff420784bebd54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:137 (kann: kann_class_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-137) · [LMX adapter: ml.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-928)

- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L951)

  Get the size of a feed node, assuming mini-batch size 1

  **Result:** size>=0; -1 if not found; -2 if found multiple

  **Call shape [`kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L951):**

  ```lm2
  ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
  ```

  **C implementation:** [kann.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-172)

  Source: [kann.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-162) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940) · [kann.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-171) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_52b5d97be6564da2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:171 (kann: kann_feed_dim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-171) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L960)

  Find a node

  **Result:** >=0 if found; -1 if not found; -2 if found multiple

  **Call shape [`kann_find`](../../docs/core_catalog/bindings/ml.lm2#L960):**

  ```lm2
  ml\kann\kann_find(input_a input_ext_flag input_ext_label)
  ```

  **C implementation:** [kann.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-153)

  Source: [kann.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-151) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940) · [kann.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-160) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_983d53368a84e5ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:160 (kann: kann_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-160) · [LMX adapter: ml.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1398)

  Enable/disable multi-threading (requiring pthread)

  **Call shape [`kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1398):**

  ```lm2
  ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  KANN splits a mini-batch to $n_threads mini-mini-batches and puts each of
  them on one thread. So far, only kann_cost() takes the advantage of
  multi-threading.

  </details>

  **C implementation — source variants:** [kann.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-319) · [kann.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-466)

  Source: [kann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-99) · [LMX adapter: ml.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390) · [kann.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-110) · [LMX adapter: ml.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_1745e1d1b7d64741).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:110 (kann: kann_mt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-110) · [LMX adapter: ml.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390)

- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L679)

  **Call shape [`kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L679):**

  ```lm2
  ml\kann\kann_shuffle(input_n input_s)
  ```

  **C implementation:** [kann.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-785)

  Source: [kann.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-203) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-673)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_3889aab2e4cf754a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:203 (kann: kann_shuffle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-203) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-673)

- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1359)

  Switch between training and prediction networks (effective only when there are switch nodes)

  **Call shape [`kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1359):**

  ```lm2
  ml\kann\kann_switch(input_a input_is_train)
  ```

  **C implementation — source variants:** [kann.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-454) · [kann.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-470)

  Source: [kann.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-182) · [LMX adapter: ml.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352) · [kann.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-188) · [LMX adapter: ml.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_13efd091c3c24235).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:188 (kann: kann_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-188) · [LMX adapter: ml.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352)

- [`ml\kann_unroll`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227)

  Unroll an RNN

  **Result:** an unrolled network, or NULL if the network is not an RNN

  **Call form `kann_unroll`:** variadic arguments require a finite typed specialization

  **C implementation:** [kann.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-113)

  Source: [kann.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-84) · [LMX description: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185) · [kann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-92) · [LMX description: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:92 (kann: kann_unroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-92) · [LMX description: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185)

- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1452)

  **Call shape [`kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1452):**

  ```lm2
  ml\kann\kann_unroll_array(input_a input_len)
  ```

  **C implementation:** [kann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-104)

  Source: [kann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-94) · [LMX adapter: ml.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1445)

  [Full method reference](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_80de6ae90386b4fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:94 (kann: kann_unroll_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-94) · [LMX adapter: ml.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1445)

- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4796)

  q15 shift to q7

  **Call shape [`local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4796):**

  ```lm2
  ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  right shift q15 to q7

  </details>

  **C implementation:** [nnom_local.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1680)

  Source: [nnom_local.c:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1679) · [nnom_local.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-883) · [LMX adapter: ml.lm2:4786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4786)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_af565c87001dd118).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:884 (nnom: local_q15_to_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-884) · [LMX adapter: ml.lm2:4786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4786)

- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5242)

  **Call shape [`local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5242):**

  ```lm2
  ml\nnom\local_q7_to_q15(input_src input_des input_size)
  ```

  **C implementation:** [nnom_local.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1659)

  Source: [nnom_local.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-881) · [LMX adapter: ml.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5234)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_909686fa87dd70c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:881 (nnom: local_q7_to_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-881) · [LMX adapter: ml.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5234)

- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5250)

  Convert Q7 to Q15

  **Call shape [`local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5250):**

  ```lm2
  ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
  ```

  **C implementation:** [nnom_local.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1639)

  Source: [nnom_local.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-879) · [LMX adapter: ml.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5234) · [nnom_local.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-880) · [LMX adapter: ml.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5234)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6a90022faed36907).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:880 (nnom: local_q7_to_q15_no_shift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-880) · [LMX adapter: ml.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5234)

- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5759)

  utils

  **Call shape [`nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5759):**

  ```lm2
  ml\nnom\nnom_alignto(input_value input_alignment)
  ```

  **C implementation:** [nnom.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-90)

  Source: [nnom.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-379) · [LMX adapter: ml.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5751) · [nnom.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-380) · [LMX adapter: ml.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5751)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_b0bda159d97e663a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:380 (nnom: nnom_alignto)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-380) · [LMX adapter: ml.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5751)

- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6697)

  return the length of the hook lists

  **Call shape [`nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6697):**

  ```lm2
  ml\nnom\nnom_hook_length(input_hook)
  ```

  **C implementation:** [nnom.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-471)

  Source: [nnom.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-470) · [nnom.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-382) · [LMX adapter: ml.lm2:6691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6691)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_eccb218bda9e84a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:382 (nnom: nnom_hook_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-382) · [LMX adapter: ml.lm2:6691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6691)

- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6708)

  return the length of the io lists

  **Call shape [`nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6708):**

  ```lm2
  ml\nnom\nnom_io_length(input_io)
  ```

  <a id="worked-capi_7a49946b58b65c95"></a>
  **LMX example · `nnom_io_length`**

  Compare the result of `nnom_io_length` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := ml\nnom\nnom_io_length(io)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [nnom.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-457)

  Source: [nnom.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-456) · [nnom.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-381) · [LMX adapter: ml.lm2:6702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6702)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7a49946b58b65c95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:381 (nnom: nnom_io_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-381) · [LMX adapter: ml.lm2:6702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6702)

- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4344)

  local static functions when libc is not available

  **Call shape [`nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4344):**

  ```lm2
  ml\nnom\nnom_set_static_buf(input_buf input_size)
  ```

  **C implementation:** [nnom.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-30)

  Source: [nnom.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-333) · [LMX adapter: ml.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4337) · [nnom.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-335) · [LMX adapter: ml.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4337)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_6f2c772ed5a15183).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:335 (nnom: nnom_set_static_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-335) · [LMX adapter: ml.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4337)

- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7102)

  the state buffer and computational buffer shape of the cell

  **Call shape [`simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7102):**

  ```lm2
  ml\nnom\simple_cell_build(input_cell)
  ```

  **C implementation:** [nnom_simple_cell.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-63)

  Source: [nnom_simple_cell.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-62) · [nnom_simple_cell.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-78) · [LMX adapter: ml.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_7fcc9a41c9868f98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6617)

  RNN cells The shape for RNN input is (batch, timestamp, feature), where batch is always 1.

  **Call shape [`simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6617):**

  ```lm2
  ml\nnom\simple_cell_s(input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SimpleCell

  Simple RNN
  unit = output shape
  type of activation

  </details>

  **C implementation:** [nnom_simple_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-30)

  Source: [nnom_simple_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-27) · [nnom_simple_cell.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-71) · [LMX adapter: ml.lm2:6610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6610)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_a159e879889e6ce9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L6950)

  Methods

  **Call shape [`upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L6950):**

  ```lm2
  ml\nnom\upsample_build(input_layer)
  ```

  **C implementation:** [nnom_upsample.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-64)

  Source: [nnom_upsample.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-46) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724) · [nnom_upsample.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-47) · [LMX adapter: ml.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_1046bf3cd132517e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6641)

  API

  **Call shape [`upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6641):**

  ```lm2
  ml\nnom\upsample_s(input_config)
  ```

  **C implementation:** [nnom_upsample.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-22)

  Source: [nnom_upsample.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-42) · [LMX adapter: ml.lm2:6634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6634) · [nnom_upsample.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-43) · [LMX adapter: ml.lm2:6634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6634)

  [Full method reference](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c07555b84e2f3e15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)

- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7685)

  **Call shape [`xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7685):**

  ```lm2
  ml\tinn\xtbuild(input_nips input_nhid input_nops)
  ```

  **C implementation:** [Tinn.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-112)

  Source: [Tinn.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-32) · [LMX adapter: ml.lm2:7678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7678)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_dc5efa89fe030619).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:32 (tinn: xtbuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-32) · [LMX adapter: ml.lm2:7678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7678)

- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7735)

  Prints an array of floats. Useful for printing predictions.

  **Call shape [`xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7735):**

  ```lm2
  ml\tinn\xtprint(input_arr input_size)
  ```

  **C implementation:** [Tinn.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-170)

  Source: [Tinn.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-169) · [Tinn.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-40) · [LMX adapter: ml.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7728)

  [Full method reference](../../docs/core_catalog/bindings/help/micro_mlp_tinn.md#method-capi_6e5e534ece637e10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:40 (tinn: xtprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-40) · [LMX adapter: ml.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7728)

[All operator groups](../operators.en.md)
