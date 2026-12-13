# kann:kann — method reference

Pinned source version: `r557 (Kautodiff r556); pinned snapshot 2025-06-06`. License: MIT.

<a id="example"></a>
## LMX example · `kad_len`

A computation node holds a matrix of two rows and three values per row. Find its flattened length.

```lm2
NodeElements:
    const: @ml\kann\kad_node_t: node
    return: int
    run:
        return: ml\kann\kad_len(node)
```

Multiplying the dimensions gives 6, the number of values needed in a flat buffer.

[`kad_len`](#method-capi_7ad113e4ebee4519)

## Practical examples

- [A derivative from a computation graph](#scenario-more_science_square_gradient)

## Function examples

[`kad_concat_array`](#worked-capi_4f0228f3ef56b3f1) · [`kad_matmul`](#worked-capi_16dff0fed62da5a2) · [`kad_max`](#worked-capi_817b4b6b9a439cb7) · [`kad_size_var`](#worked-capi_227a6b14a1d4413d)

[`kad_softmax`](#worked-capi_fb101f6e5bfe5032) · [`kann_cost`](#worked-capi_1fe190d17f88d382) · [`kann_layer_cost`](#worked-capi_b375eb2557b3da84)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_493263fca773885a"></a>
## `kad_1minus`

f(x) = 1 - x

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_1minus ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_1minus`](../ml.lm2#L1589):**

```lm2
ml\kann\kad_1minus(input_x)
```

**Macro-generated implementation:** [kautodiff.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-121) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-180) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:180 (kann: kad_1minus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-180) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_80dab22db0aeaf31"></a>
## `kad_add`

operators taking two operands

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_add`](../ml.lm2#L1671):**

```lm2
ml\kann\kad_add(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-102) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-147) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664) · [kautodiff.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-148) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:148 (kann: kad_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-148) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_6fc5b2ad9b567664"></a>
## `kad_avg`

operators taking an indefinite number of operands (e.g. pooling)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_avg ( int n , kad_node_t * * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_avg`](../ml.lm2#L752):**

```lm2
ml\kann\kad_avg(input_n input_x)
```

**C implementation:** [kautodiff.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-240)

Source: [kautodiff.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-187) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744) · [kautodiff.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-188) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:188 (kann: kad_avg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-188) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)


<a id="method-capi_0d27fe4c69897794"></a>
## `kad_avg1d`

1D average pooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `kernel_size` | `int` | Spatial length of the one-dimensional kernel or pooling window. † |
| `stride` | `int` | Step between neighboring one-dimensional convolution or pooling windows. † |
| `pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_avg1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_avg1d`](../ml.lm2#L1171):**

```lm2
ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
```

**C implementation:** [kautodiff.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-216)

Source: [kautodiff.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-169) · [LMX adapter: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:169 (kann: kad_avg1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-169) · [LMX adapter: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)


<a id="method-capi_1f4d7d8662a7a2f8"></a>
## `kad_ce_bin`

binary cross-entropy for (0,1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_bin`](../ml.lm2#L1678):**

```lm2
ml\kann\kad_ce_bin(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-108) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-158) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:158 (kann: kad_ce_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-158) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_d1db985db8c3b958"></a>
## `kad_ce_bin_neg`

binary cross-entropy for (-1,1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_bin_neg`](../ml.lm2#L1685):**

```lm2
ml\kann\kad_ce_bin_neg(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-109) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-159) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:159 (kann: kad_ce_bin_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-159) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_a3b11324a4cc9e7e"></a>
## `kad_ce_multi`

multi-class cross-entropy; x is the preidction and y is the truth

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_multi`](../ml.lm2#L1692):**

```lm2
ml\kann\kad_ce_multi(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-107) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-157) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:157 (kann: kad_ce_multi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-157) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_9d3550c78423a741"></a>
## `kad_ce_multi_weighted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pred` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `truth` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `weight` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi_weighted ( kad_node_t * pred , kad_node_t * truth , kad_node_t * weight )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_multi_weighted`](../ml.lm2#L1579):**

```lm2
ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
```

**C implementation:** [kautodiff.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-125)

Source: [kautodiff.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-160) · [LMX adapter: ml.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1572)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:160 (kann: kad_ce_multi_weighted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-160) · [LMX adapter: ml.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1572)


<a id="method-capi_aae615381212e700"></a>
## `kad_check_grad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `a` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `from` | `int` | Graph-node index of the scalar result whose analytical gradient is checked numerically. † |

```c
void kad_check_grad ( int n , kad_node_t * * a , int from )
```

**Native result:** `void`.

**Call shape [`kad_check_grad`](../ml.lm2#L794):**

```lm2
ml\kann\kad_check_grad(input_n input_a input_from)
```

**C implementation:** [kautodiff.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2407)

Source: [kautodiff.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-224) · [LMX adapter: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:224 (kann: kad_check_grad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-224) · [LMX adapter: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)


<a id="method-capi_1c6ca95c37cb29f1"></a>
## `kad_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `batch_size` | `int` | Batch dimension to apply to the graph; synchronization also supports its documented query mode. † |

**LMX result type:** `@@kad_node_t`.

```c
kad_node_t * * kad_clone ( int n , kad_node_t * * v , int batch_size )
```

**Native result:** `kad_node_t * *`.

**Call shape [`kad_clone`](../ml.lm2#L830):**

```lm2
ml\kann\kad_clone(input_n input_v input_batch_size)
```

**C implementation:** [kautodiff.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-698)

Source: [kautodiff.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-140) · [LMX adapter: ml.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-820)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:140 (kann: kad_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-140) · [LMX adapter: ml.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-820)


<a id="method-capi_95a3f31afcb314b8"></a>
## `kad_cmul`

f(x,y) = x * y^T (column-wise matrix product; i.e. y is transposed)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_cmul`](../ml.lm2#L1699):**

```lm2
ml\kann\kad_cmul(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-105) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-153) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:153 (kann: kad_cmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-153) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_7e95130378a9b29c"></a>
## `kad_compile`

an alternative API to above

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_node` | `@int` | Receives the number of nodes in the compiled graph. † |
| `n_roots` | `int` | Number of root nodes from which the computation graph is collected. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@@kad_node_t`.

```c
kad_node_t * * kad_compile ( int * n_node , int n_roots , ... )
```

**Native result:** `kad_node_t * *`.

**Call form `kad_compile`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-481)

Source: [kautodiff.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-100) · [LMX description: kann_kann.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-60)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:100 (kann: kad_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-100) · [LMX description: kann_kann.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-60)


<a id="method-capi_edcf4e1e498559b6"></a>
## `kad_compile_array`

Compile/linearize a computational graph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_node` | `@int` | number of nodes (out) |
| `n_roots` | `int` | number of nodes without predecessors |
| `roots` | `@@kad_node_t` | list of nodes without predecessors |

**LMX result type:** `@@kad_node_t`.

```c
kad_node_t * * kad_compile_array ( int * n_node , int n_roots , kad_node_t * * roots )
```

**Result:** list of nodes, of size *n_node

**Call shape [`kad_compile_array`](../ml.lm2#L976):**

```lm2
ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
```

<details>
<summary>Details from the library documentation</summary>

IMPORTANT: kad_node_t::tmp MUST BE set to zero before calling this function

</details>

**C implementation:** [kautodiff.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-432)

Source: [kautodiff.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-431) · [kautodiff.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-89) · [LMX adapter: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-965) · [kautodiff.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-98) · [LMX adapter: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-965)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:98 (kann: kad_compile_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-98) · [LMX adapter: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-965)


<a id="method-capi_e381295b3ef30304"></a>
## `kad_concat`

concatenate on the axis-th dimension

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_concat ( int axis , int n , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kad_concat`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-319)

Source: [kautodiff.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-199) · [LMX description: kann_kann.lmx:62](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:199 (kann: kad_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-199) · [LMX description: kann_kann.lmx:62](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-62)


<a id="method-capi_4f0228f3ef56b3f1"></a>
## `kad_concat_array`

the array version of concat

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `p` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_concat_array ( int axis , int n , kad_node_t * * p )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_concat_array`](../ml.lm2#L668):**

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

**C implementation:** [kautodiff.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-306)

Source: [kautodiff.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-200) · [LMX adapter: ml.lm2:659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-659)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:200 (kann: kad_concat_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-200) · [LMX adapter: ml.lm2:659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-659)


<a id="method-capi_146cd3b48f3751fd"></a>
## `kad_const`

a constant; no gradients computed; not unrolled

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@float` | Storage for the leaf node's constant or trainable tensor values. † |
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_const ( float * x , int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kad_const`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-43)

Source: [kautodiff.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-144) · [LMX description: kann_kann.lmx:64](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-64)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:144 (kann: kad_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-144) · [LMX description: kann_kann.lmx:64](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-64)


<a id="method-capi_7b3d5a05d701bded"></a>
## `kad_conv1d`

1D convolution with weight flipped

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `w` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `stride` | `int` | Step between neighboring one-dimensional convolution or pooling windows. † |
| `pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_conv1d ( kad_node_t * x , kad_node_t * w , int stride , int pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_conv1d`](../ml.lm2#L1268):**

```lm2
ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
```

**C implementation:** [kautodiff.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-194)

Source: [kautodiff.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-167) · [LMX adapter: ml.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1257)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:167 (kann: kad_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-167) · [LMX adapter: ml.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1257)


<a id="method-capi_8a9b2a5916660091"></a>
## `kad_conv2d`

2D convolution with weight matrix flipped

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `w` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `r_stride` | `int` | Vertical step between neighboring windows. † |
| `c_stride` | `int` | Horizontal step between neighboring windows. † |
| `r_pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |
| `c_pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_conv2d ( kad_node_t * x , kad_node_t * w , int r_stride , int c_stride , int r_pad , int c_pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_conv2d`](../ml.lm2#L1287):**

```lm2
ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

**C implementation:** [kautodiff.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-163)

Source: [kautodiff.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-165) · [LMX adapter: ml.lm2:1273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1273)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:165 (kann: kad_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-165) · [LMX adapter: ml.lm2:1273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1273)


<a id="method-capi_7acc2c90845727a8"></a>
## `kad_delete`

deallocate a compiled/linearized graph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `a` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

```c
void kad_delete ( int n , kad_node_t * * a )
```

**Native result:** `void`.

**Call shape [`kad_delete`](../ml.lm2#L722):**

```lm2
ml\kann\kad_delete(input_n input_a)
```

<details>
<summary>Details from the library documentation</summary>

*********************************
Miscellaneous on compiled graphs *
**********************************

</details>

**C implementation:** [kautodiff.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-500)

Source: [kautodiff.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-496) · [kautodiff.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-101) · [LMX adapter: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:101 (kann: kad_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-101) · [LMX adapter: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)


<a id="method-capi_183edfa08931b8ec"></a>
## `kad_drand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@` | Optional RNG state; null selects the library's shared xoroshiro generator state. † |

**LMX result type:** `double`.

```c
double kad_drand ( void * d )
```

**Native result:** `double`.

**Call shape [`kad_drand`](../ml.lm2#L1524):**

```lm2
ml\kann\kad_drand(input_d)
```

**C implementation:** [kautodiff.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1036)

Source: [kautodiff.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-217) · [LMX adapter: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:217 (kann: kad_drand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-217) · [LMX adapter: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)


<a id="method-capi_8ed8aa4bf8d2484a"></a>
## `kad_drand_normal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@` | Optional RNG state; null selects the library's shared xoroshiro generator state. † |

**LMX result type:** `double`.

```c
double kad_drand_normal ( void * d )
```

**Native result:** `double`.

**Call shape [`kad_drand_normal`](../ml.lm2#L1529):**

```lm2
ml\kann\kad_drand_normal(input_d)
```

**C implementation:** [kautodiff.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1043)

Source: [kautodiff.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-218) · [LMX adapter: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:218 (kann: kad_drand_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-218) · [LMX adapter: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1519)


<a id="method-capi_8e7c0206ace0253f"></a>
## `kad_dropout`

dropout at rate r

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `r` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_dropout`](../ml.lm2#L1660):**

```lm2
ml\kann\kad_dropout(input_x input_r)
```

<details>
<summary>Details from the library documentation</summary>

******* Sampling related *********

</details>

**C implementation:** [kautodiff.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-275)

Source: [kautodiff.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-273) · [kautodiff.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-171) · [LMX adapter: ml.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1653)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:171 (kann: kad_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-171) · [LMX adapter: ml.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1653)


<a id="method-capi_c064cb719c5aec17"></a>
## `kad_eval_at`

Compute the value at a node

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `@@kad_node_t` | list of nodes |
| `from` | `int` | compute the value at this node, 0<=from<n |

**LMX result type:** `const: @float`.

```c
const float * kad_eval_at ( int n , kad_node_t * * a , int from )
```

**Result:** a pointer to the value (pointing to kad_node_t::x, so don't call
free() on it!)

**Call shape [`kad_eval_at`](../ml.lm2#L782):**

```lm2
ml\kann\kad_eval_at(input_n input_a input_from)
```

**C implementation:** [kautodiff.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-564)

Source: [kautodiff.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-103) · [LMX adapter: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771) · [kautodiff.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-113) · [LMX adapter: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:113 (kann: kad_eval_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-113) · [LMX adapter: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-771)


<a id="method-capi_537e70060657cbbf"></a>
## `kad_eval_marked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `a` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

```c
void kad_eval_marked ( int n , kad_node_t * * a )
```

**Native result:** `void`.

**Call shape [`kad_eval_marked`](../ml.lm2#L728):**

```lm2
ml\kann\kad_eval_marked(input_n input_a)
```

**C implementation:** [kautodiff.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-554)

Source: [kautodiff.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-115) · [LMX adapter: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:115 (kann: kad_eval_marked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-115) · [LMX adapter: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-715)


<a id="method-capi_e09e074b7201c279"></a>
## `kad_exp`

f(x) = exp(x)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_exp ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_exp`](../ml.lm2#L1595):**

```lm2
ml\kann\kad_exp(input_x)
```

**Macro-generated implementation:** [kautodiff.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-115) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-181) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:181 (kann: kad_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-181) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_e4fc1ecd376b769e"></a>
## `kad_feed`

an input/output; no gradients computed; unrolled

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_feed ( int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kad_feed`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-51)

Source: [kautodiff.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-145) · [LMX description: kann_kann.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-76)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:145 (kann: kad_feed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-145) · [LMX description: kann_kann.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-76)


<a id="method-capi_bf54fd4d9e028445"></a>
## `kad_grad`

Compute gradient

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `@@kad_node_t` | list of nodes |
| `from` | `int` | the function node; must be a scalar (compute \nabla a[from]) |

```c
void kad_grad ( int n , kad_node_t * * a , int from )
```

**Native result:** `void`.

**Call shape [`kad_grad`](../ml.lm2#L802):**

```lm2
ml\kann\kad_grad(input_n input_a input_from)
```

**C implementation:** [kautodiff.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-573)

Source: [kautodiff.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-118) · [LMX adapter: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786) · [kautodiff.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-125) · [LMX adapter: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:125 (kann: kad_grad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-125) · [LMX adapter: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-786)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7ad113e4ebee4519"></a>
## `kad_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
static int kad_len ( const kad_node_t * p )
```

**Native result:** `int`.

**Call shape [`kad_len`](../ml.lm2#L1558):**

```lm2
ml\kann\kad_len(input_p)
```

**Implementation in header:** [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)

Source: [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:239 (kann: kad_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239) · [LMX adapter: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1553)


<a id="method-capi_1e57c1dc4f7e1a5d"></a>
## `kad_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `_n_node` | `@int` | Receives the number of graph nodes read from the file. † |

**LMX result type:** `@@kad_node_t`.

```c
kad_node_t * * kad_load ( FILE * fp , int * _n_node )
```

**Native result:** `kad_node_t * *`.

**Call shape [`kad_load`](../ml.lm2#L900):**

```lm2
ml\kann\kad_load(input_fp input__n_node)
```

**C implementation:** [kautodiff.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-654)

Source: [kautodiff.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-211) · [LMX adapter: ml.lm2:893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-893)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:211 (kann: kad_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-211) · [LMX adapter: ml.lm2:893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-893)


<a id="method-capi_72358cb238599186"></a>
## `kad_log`

f(x) = log(x)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_log ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_log`](../ml.lm2#L1601):**

```lm2
ml\kann\kad_log(input_x)
```

**Macro-generated implementation:** [kautodiff.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-114) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-182) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:182 (kann: kad_log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-182) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_16dff0fed62da5a2"></a>
## `kad_matmul`

f(x,y) = x * y (general matrix product)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_matmul`](../ml.lm2#L1706):**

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

**Macro-generated implementation:** [kautodiff.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-106) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-152) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:152 (kann: kad_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-152) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_817b4b6b9a439cb7"></a>
## `kad_max`

f(x_1,...,x_n) = max{x_1,...,x_n} (max pooling)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_max ( int n , kad_node_t * * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_max`](../ml.lm2#L759):**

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

**C implementation:** [kautodiff.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-241)

Source: [kautodiff.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-189) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:189 (kann: kad_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-189) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)


<a id="method-capi_555b84f912adce3d"></a>
## `kad_max1d`

1D max pooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `kernel_size` | `int` | Spatial length of the one-dimensional kernel or pooling window. † |
| `stride` | `int` | Step between neighboring one-dimensional convolution or pooling windows. † |
| `pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_max1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_max1d`](../ml.lm2#L1181):**

```lm2
ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
```

**C implementation:** [kautodiff.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-205)

Source: [kautodiff.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-168) · [LMX adapter: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:168 (kann: kad_max1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-168) · [LMX adapter: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1160)


<a id="method-capi_b7b6ab957e334eed"></a>
## `kad_max2d`

2D max pooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `kernel_h` | `int` | Kernel or pooling-window height in spatial elements. † |
| `kernel_w` | `int` | Kernel or pooling-window width in spatial elements. † |
| `r_stride` | `int` | Vertical step between neighboring windows. † |
| `c_stride` | `int` | Horizontal step between neighboring windows. † |
| `r_pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |
| `c_pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_max2d ( kad_node_t * x , int kernel_h , int kernel_w , int r_stride , int c_stride , int r_pad , int c_pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_max2d`](../ml.lm2#L1217):**

```lm2
ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

**C implementation:** [kautodiff.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-174)

Source: [kautodiff.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-166) · [LMX adapter: ml.lm2:1202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1202)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:166 (kann: kad_max2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-166) · [LMX adapter: ml.lm2:1202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1202)


<a id="method-capi_397d0229a9f7e297"></a>
## `kad_mse`

loss functions; output scalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_mse`](../ml.lm2#L1713):**

```lm2
ml\kann\kad_mse(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-110) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-155) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664) · [kautodiff.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-156) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:156 (kann: kad_mse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-156) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_ce1f500ab4ff820d"></a>
## `kad_mul`

f(x,y) = x * y (generalized element-wise product)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_mul`](../ml.lm2#L1720):**

```lm2
ml\kann\kad_mul(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-104) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-150) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:150 (kann: kad_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-150) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_b3accdba75eb3d12"></a>
## `kad_n_pivots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_v` | `int` | Number of graph nodes inspected for recurrent unrolling pivots. † |
| `v` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_n_pivots ( int n_v , kad_node_t * * v )
```

**Native result:** `int`.

**Call shape [`kad_n_pivots`](../ml.lm2#L711):**

```lm2
ml\kann\kad_n_pivots(input_n_v input_v)
```

**C implementation:** [kautodiff.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-785)

Source: [kautodiff.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-138) · [LMX adapter: ml.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-704)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:138 (kann: kad_n_pivots)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-138) · [LMX adapter: ml.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-704)


<a id="method-capi_dccb406a03bf0fe2"></a>
## `kad_print_graph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

```c
void kad_print_graph ( FILE * fp , int n , kad_node_t * * v )
```

**Native result:** `void`.

**Call shape [`kad_print_graph`](../ml.lm2#L888):**

```lm2
ml\kann\kad_print_graph(input_fp input_n input_v)
```

**C implementation:** [kautodiff.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2369)

Source: [kautodiff.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-223) · [LMX adapter: ml.lm2:880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-880)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:223 (kann: kad_print_graph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-223) · [LMX adapter: ml.lm2:880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-880)


<a id="method-capi_54617fea29b749fb"></a>
## `kad_rand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@` | Optional RNG state; null selects the library's shared xoroshiro generator state. † |

**LMX result type:** `uint64_t`.

```c
uint64_t kad_rand ( void * d )
```

**Native result:** `uint64_t`.

**Call shape [`kad_rand`](../ml.lm2#L1538):**

```lm2
ml\kann\kad_rand(input_d)
```

**C implementation:** [kautodiff.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1034)

Source: [kautodiff.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-216) · [LMX adapter: ml.lm2:1533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1533)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:216 (kann: kad_rand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-216) · [LMX adapter: ml.lm2:1533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1533)


<a id="method-capi_b47aaf864360e49c"></a>
## `kad_reduce_mean`

tf.reduce_mean(x, axis)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_reduce_mean`](../ml.lm2#L1089):**

```lm2
ml\kann\kad_reduce_mean(input_x input_axis)
```

**C implementation:** [kautodiff.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-271)

Source: [kautodiff.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-195) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:195 (kann: kad_reduce_mean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-195) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)


<a id="method-capi_5fdf576e49f0284d"></a>
## `kad_reduce_sum`

dimension reduction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_reduce_sum`](../ml.lm2#L1096):**

```lm2
ml\kann\kad_reduce_sum(input_x input_axis)
```

**C implementation:** [kautodiff.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-270)

Source: [kautodiff.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-193) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081) · [kautodiff.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-194) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:194 (kann: kad_reduce_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-194) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)


<a id="method-capi_e3ace1753ea180a3"></a>
## `kad_relu`

f(x) = max{0,x} (element-wise rectifier, aka ReLU)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_relu ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_relu`](../ml.lm2#L1607):**

```lm2
ml\kann\kad_relu(input_x)
```

**Macro-generated implementation:** [kautodiff.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-120) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-178) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: kautodiff.h:178 (kann: kad_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-178) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_4073921fff24b830"></a>
## `kad_reshape`

reshape; similar behavior to TensorFlow's reshape()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `d` | `@int` | New dimension lengths for the graph node's tensor. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reshape ( kad_node_t * x , int n_d , int * d )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_reshape`](../ml.lm2#L1252):**

```lm2
ml\kann\kad_reshape(input_x input_n_d input_d)
```

**C implementation:** [kautodiff.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-333)

Source: [kautodiff.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-201) · [LMX adapter: ml.lm2:1242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:201 (kann: kad_reshape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-201) · [LMX adapter: ml.lm2:1242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1242)


<a id="method-capi_533806aa41edf27e"></a>
## `kad_reverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reverse ( kad_node_t * x , int axis )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_reverse`](../ml.lm2#L1102):**

```lm2
ml\kann\kad_reverse(input_x input_axis)
```

**C implementation:** [kautodiff.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-346)

Source: [kautodiff.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-202) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:202 (kann: kad_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-202) · [LMX adapter: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1081)


<a id="method-capi_7ebca89b3babe0f7"></a>
## `kad_rng`

random number generator

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * kad_rng ( void )
```

**Native result:** `void *`.

**Call shape [`kad_rng`](../ml.lm2#L1506):**

```lm2
ml\kann\kad_rng()
```

**C implementation:** [kautodiff.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1025)

Source: [kautodiff.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-213) · [LMX adapter: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500) · [kautodiff.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-214) · [LMX adapter: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:214 (kann: kad_rng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-214) · [LMX adapter: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1500)


<a id="method-capi_b54805fbdc7aaa3a"></a>
## `kad_sample_normal`

f(x) = x * r, where r is drawn from a standard normal distribution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sample_normal ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_sample_normal`](../ml.lm2#L1613):**

```lm2
ml\kann\kad_sample_normal(input_x)
```

**C implementation:** [kautodiff.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-283)

Source: [kautodiff.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-172) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:172 (kann: kad_sample_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-172) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_8ca04975c53f90b0"></a>
## `kad_save`

graph I/O

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `n_node` | `int` | Number of entries in `node`. † |
| `node` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_save ( FILE * fp , int n_node , kad_node_t * * node )
```

**Native result:** `int`.

**Call shape [`kad_save`](../ml.lm2#L876):**

```lm2
ml\kann\kad_save(input_fp input_n_node input_node)
```

**C implementation:** [kautodiff.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-644)

Source: [kautodiff.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-209) · [LMX adapter: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866) · [kautodiff.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-210) · [LMX adapter: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:210 (kann: kad_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-210) · [LMX adapter: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-866)


<a id="method-capi_f5acc2ba3448dc12"></a>
## `kad_saxpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of vector elements in y += a*x. † |
| `a` | `float` | Scalar multiplier of x in y += a*x. † |
| `x` | `const: @float` | Input vector added after multiplication by a. † |
| `y` | `@float` | Vector updated in place by adding a*x. † |

```c
void kad_saxpy ( int n , float a , const float * x , float * y )
```

**Native result:** `void`.

**Call shape [`kad_saxpy`](../ml.lm2#L654):**

```lm2
ml\kann\kad_saxpy(input_n input_a input_x input_y)
```

**C implementation:** [kautodiff.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-941)

Source: [kautodiff.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-219) · [LMX adapter: ml.lm2:644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-644)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:219 (kann: kad_saxpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-219) · [LMX adapter: ml.lm2:644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-644)


<a id="method-capi_9edc40f460c113ad"></a>
## `kad_select`

f(x_1,...,x_n;i) = x_i (select pooling; -1 for the last)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `which` | `int` | Zero-based operand index selected by this graph node. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_select ( int n , kad_node_t * * x , int which )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_select`](../ml.lm2#L844):**

```lm2
ml\kann\kad_select(input_n input_x input_which)
```

**C implementation:** [kautodiff.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-244)

Source: [kautodiff.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-191) · [LMX adapter: ml.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:191 (kann: kad_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-191) · [LMX adapter: ml.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-834)


<a id="method-capi_eef0bca8b0e898ae"></a>
## `kad_sigm`

f(x) = 1/(1+exp(-x)) (element-wise sigmoid)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sigm ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_sigm`](../ml.lm2#L1619):**

```lm2
ml\kann\kad_sigm(input_x)
```

**Macro-generated implementation:** [kautodiff.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-118) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-176) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:176 (kann: kad_sigm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-176) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_bd040247e2c7073a"></a>
## `kad_sin`

f(x) = sin(x)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sin ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_sin`](../ml.lm2#L1625):**

```lm2
ml\kann\kad_sin(input_x)
```

**Macro-generated implementation:** [kautodiff.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-116) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-183) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:183 (kann: kad_sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-183) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_487e691987a71e0b"></a>
## `kad_size_const`

total size of all constants

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@kad_node_t_ptr_const` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_size_const ( int n , kad_node_t * const * v )
```

**Native result:** `int`.

**Call shape [`kad_size_const`](../ml.lm2#L692):**

```lm2
ml\kann\kad_size_const(input_n input_v)
```

**C implementation:** [kautodiff.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-522)

Source: [kautodiff.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-207) · [LMX adapter: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:207 (kann: kad_size_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-207) · [LMX adapter: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)


<a id="method-capi_227a6b14a1d4413d"></a>
## `kad_size_var`

miscellaneous operations on a compiled graph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@kad_node_t_ptr_const` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_size_var ( int n , kad_node_t * const * v )
```

**Native result:** `int`.

**Call shape [`kad_size_var`](../ml.lm2#L699):**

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

**C implementation:** [kautodiff.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-513)

Source: [kautodiff.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-205) · [LMX adapter: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684) · [kautodiff.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-206) · [LMX adapter: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:206 (kann: kad_size_var)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-206) · [LMX adapter: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-684)


<a id="method-capi_dd6ecbf6637bcea5"></a>
## `kad_slice`

special operators

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |
| `start` | `int` | First index included in the slice along axis. † |
| `end` | `int` | Exclusive end index of the slice along axis. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_slice ( kad_node_t * x , int axis , int start , int end )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_slice`](../ml.lm2#L1156):**

```lm2
ml\kann\kad_slice(input_x input_axis input_start input_end)
```

<details>
<summary>Details from the library documentation</summary>

******* Miscellaneous *********

</details>

**C implementation:** [kautodiff.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-293)

Source: [kautodiff.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-291) · [kautodiff.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-197) · [LMX adapter: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1146) · [kautodiff.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-198) · [LMX adapter: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:198 (kann: kad_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-198) · [LMX adapter: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1146)


<a id="method-capi_fb101f6e5bfe5032"></a>
## `kad_softmax`

f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_softmax ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_softmax`](../ml.lm2#L1631):**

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

**Macro-generated implementation:** [kautodiff.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-122) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-179) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:179 (kann: kad_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-179) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_9124310967e14942"></a>
## `kad_square`

operators taking one operand

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_square ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_square`](../ml.lm2#L1637):**

```lm2
ml\kann\kad_square(input_x)
```

**Macro-generated implementation:** [kautodiff.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-117) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-174) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583) · [kautodiff.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-175) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:175 (kann: kad_square)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-175) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_851fa6042ed5b2f6"></a>
## `kad_srand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@` | Optional RNG state; null selects the library's shared xoroshiro generator state. † |
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
void kad_srand ( void * d , uint64_t seed )
```

**Native result:** `void`.

**Call shape [`kad_srand`](../ml.lm2#L923):**

```lm2
ml\kann\kad_srand(input_d input_seed)
```

**C implementation:** [kautodiff.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1017)

Source: [kautodiff.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-215) · [LMX adapter: ml.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-917)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:215 (kann: kad_srand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-215) · [LMX adapter: ml.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-917)


<a id="method-capi_d2bdf71a24b82150"></a>
## `kad_stack`

f(x_1,...,x_n) = [x_1,...,x_n] (stack pooling)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_stack ( int n , kad_node_t * * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_stack`](../ml.lm2#L766):**

```lm2
ml\kann\kad_stack(input_n input_x)
```

**C implementation:** [kautodiff.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-242)

Source: [kautodiff.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-190) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:190 (kann: kad_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-190) · [LMX adapter: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-744)


<a id="method-capi_6b5aa5f227feafa6"></a>
## `kad_stdnorm`

layer normalization; applied to the last dimension

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_stdnorm ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_stdnorm`](../ml.lm2#L1643):**

```lm2
ml\kann\kad_stdnorm(input_x)
```

**Macro-generated implementation:** [kautodiff.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-123) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-185) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:185 (kann: kad_stdnorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-185) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_1bba56aa1b23597c"></a>
## `kad_sub`

f(x,y) = x - y (generalized element-wise subtraction)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_sub`](../ml.lm2#L1727):**

```lm2
ml\kann\kad_sub(input_x input_y)
```

**Macro-generated implementation:** [kautodiff.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-103) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-149) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:149 (kann: kad_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-149) · [LMX adapter: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1664)


<a id="method-capi_d11d46cdc06bf60e"></a>
## `kad_switch`

manually (as a hyperparameter) choose one input, default to 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `p` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_switch ( int n , kad_node_t * * p )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_switch`](../ml.lm2#L740):**

```lm2
ml\kann\kad_switch(input_n input_p)
```

**C implementation:** [kautodiff.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-357)

Source: [kautodiff.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-203) · [LMX adapter: ml.lm2:732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-732)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:203 (kann: kad_switch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-203) · [LMX adapter: ml.lm2:732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-732)


<a id="method-capi_bbe56b2d98652970"></a>
## `kad_sync_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `batch_size` | `int` | Batch dimension to apply to the graph; synchronization also supports its documented query mode. † |

**LMX result type:** `int`.

```c
int kad_sync_dim ( int n , kad_node_t * * v , int batch_size )
```

**Native result:** `int`.

**Call shape [`kad_sync_dim`](../ml.lm2#L816):**

```lm2
ml\kann\kad_sync_dim(input_n input_v input_batch_size)
```

**C implementation:** [kautodiff.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-401)

Source: [kautodiff.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-116) · [LMX adapter: ml.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-806)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:116 (kann: kad_sync_dim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-116) · [LMX adapter: ml.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-806)


<a id="method-capi_93e5cb805bbdc6a6"></a>
## `kad_tanh`

f(x) = (1-exp(-2x)) / (1+exp(-2x)) (element-wise tanh)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_tanh ( kad_node_t * x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kad_tanh`](../ml.lm2#L1649):**

```lm2
ml\kann\kad_tanh(input_x)
```

**Macro-generated implementation:** [kautodiff.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-119) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-177) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:177 (kann: kad_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-177) · [LMX adapter: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1583)


<a id="method-capi_19befc21ee3d9778"></a>
## `kad_trap_fe`

debugging routines

### Arguments

No arguments.

```c
void kad_trap_fe ( void )
```

**Native result:** `void`.

**Call shape [`kad_trap_fe`](../ml.lm2#L1514):**

```lm2
ml\kann\kad_trap_fe()
```

<details>
<summary>Details from the library documentation</summary>

***********************
** Debugging routines ***
************************

</details>

**C implementation:** [kautodiff.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2362)

Source: [kautodiff.c:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2358) · [kautodiff.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-221) · [LMX adapter: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1509) · [kautodiff.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-222) · [LMX adapter: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1509)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:222 (kann: kad_trap_fe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-222) · [LMX adapter: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1509)


<a id="method-capi_d66a0ee11268cb80"></a>
## `kad_unroll`

Unroll a recurrent computation graph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_v` | `int` | number of nodes |
| `v` | `@@kad_node_t` | list of nodes |
| `new_n` | `@int` | number of nodes in the unrolled graph (out) |
| `len` | `@int` | how many times to unroll, one for each pivot |

**LMX result type:** `@@kad_node_t`.

```c
kad_node_t * * kad_unroll ( int n_v , kad_node_t * * v , int * new_n , int * len )
```

**Result:** list of nodes in the unrolled graph

**Call shape [`kad_unroll`](../ml.lm2#L861):**

```lm2
ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
```

**C implementation:** [kautodiff.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-793)

Source: [kautodiff.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-127) · [LMX adapter: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849) · [kautodiff.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-137) · [LMX adapter: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:137 (kann: kad_unroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-137) · [LMX adapter: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-849)


<a id="method-capi_4955583869d30c7f"></a>
## `kad_var`

define a variable, a constant or a feed (placeholder in TensorFlow)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@float` | Storage for the leaf node's constant or trainable tensor values. † |
| `g` | `@float` | Gradient storage associated with the trainable leaf values. † |
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_var ( float * x , float * g , int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kad_var`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-59)

Source: [kautodiff.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-142) · [LMX description: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125) · [kautodiff.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-143) · [LMX description: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kautodiff.h:143 (kann: kad_var)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-143) · [LMX description: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-125)


<a id="method-capi_08c8ddbefc4d01b5"></a>
## `kann_RMSprop`

RMSprop update

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of variables |
| `h0` | `float` | learning rate |
| `h` | `const: @float` | per-variable learning rate; NULL if not applicable |
| `decay` | `float` | RMSprop decay; use 0.9 if unsure |
| `g` | `const: @float` | gradient, of size n |
| `t` | `@float` | variables to change |
| `r` | `@float` | memory, of size n |

```c
void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )
```

**Native result:** `void`.

**Call shape [`kann_RMSprop`](../ml.lm2#L639):**

```lm2
ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
```

<details>
<summary>Details from the library documentation</summary>

************************
** @@MIN: minimization ***
*************************

</details>

**C implementation — source variants:** [kann.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-802) · [kann.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-826)

Source: [kann.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-795) · [kann.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-190) · [LMX adapter: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-623) · [kann.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-201) · [LMX adapter: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-623)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:201 (kann: kann_RMSprop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-201) · [LMX adapter: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-623)


<a id="method-capi_b195ba9b508e75b0"></a>
## `kann_apply1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `x` | `@float` | Input feature vector for one sample. † |

**LMX result type:** `const: @float`.

```c
const float * kann_apply1 ( kann_t * a , float * x )
```

**Native result:** `const float *`.

**Call shape [`kann_apply1`](../ml.lm2#L1425):**

```lm2
ml\kann\kann_apply1(input_a input_x)
```

**C implementation:** [kann.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-989)

Source: [kann.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-237) · [LMX adapter: ml.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1418)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:237 (kann: kann_apply1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-237) · [LMX adapter: ml.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1418)


<a id="method-capi_e213f6a3d82e06a9"></a>
## `kann_apply1_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `x` | `@float` | Input feature vector for one sample. † |
| `ext_flag` | `int` | External node flags selecting which graph outputs to evaluate. † |
| `ext_label` | `int` | External node label selecting the requested output. † |

**LMX result type:** `const: @float`.

```c
const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )
```

**Native result:** `const float *`.

**Call shape [`kann_apply1_to`](../ml.lm2#L1440):**

```lm2
ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
```

**C implementation:** [kann.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-978)

Source: [kann.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-236) · [LMX adapter: ml.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1430)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:236 (kann: kann_apply1_to)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-236) · [LMX adapter: ml.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1430)


<a id="method-capi_20ff420784bebd54"></a>
## `kann_class_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @kann_t` | Neural-network model managed by KANN. † |
| `base` | `@int` | Receives the number of classification decisions counted when calculating the error total. † |

**LMX result type:** `int`.

```c
int kann_class_error ( const kann_t * ann , int * base )
```

**Native result:** `int`.

**Call shape [`kann_class_error`](../ml.lm2#L935):**

```lm2
ml\kann\kann_class_error(input_ann input_base)
```

**C implementation — source variants:** [kann.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-442) · [kann.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-469)

Source: [kann.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-137) · [LMX adapter: ml.lm2:928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-928)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:137 (kann: kann_class_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-137) · [LMX adapter: ml.lm2:928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-928)


<a id="method-capi_8fb2804d47c5dcac"></a>
## `kann_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `batch_size` | `int` | Batch dimension to apply to the graph; synchronization also supports its documented query mode. † |

**LMX result type:** `@kann_t`.

```c
kann_t * kann_clone ( kann_t * a , int batch_size )
```

**Native result:** `kann_t *`.

**Call shape [`kann_clone`](../ml.lm2#L1348):**

```lm2
ml\kann\kann_clone(input_a input_batch_size)
```

**C implementation:** [kann.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-94)

Source: [kann.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-95) · [LMX adapter: ml.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1340)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:95 (kann: kann_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-95) · [LMX adapter: ml.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1340)


<a id="method-capi_82c432d9de452161"></a>
## `kann_copy_mt`

Copy internal values back to a node

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `mbs` | `int` | mini-batch size; use kad_sync_dim(a->n, a->v, -1) for robustness to RNN |
| `i` | `int` | node ID |

```c
void kann_copy_mt ( kann_t * a , int mbs , int i )
```

**Native result:** `void`.

**Call shape [`kann_copy_mt`](../ml.lm2#L1386):**

```lm2
ml\kann\kann_copy_mt(input_a input_mbs input_i)
```

<details>
<summary>Details from the library documentation</summary>

In the multi-threading mode, node values are stored in kann_t::mt but not in
each node. This function copies values back to a specified node.

</details>

**C implementation:** [kann.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-409)

Source: [kann.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-139) · [LMX adapter: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378) · [kann.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-149) · [LMX adapter: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:149 (kann: kann_copy_mt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-149) · [LMX adapter: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1378)


<a id="method-capi_1fe190d17f88d382"></a>
## `kann_cost`

Compute the cost and optionally gradients

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `cost_label` | `int` | required external label |
| `cal_grad` | `int` | whether to compute gradients |

**LMX result type:** `float`.

```c
float kann_cost ( kann_t * a , int cost_label , int cal_grad )
```

**Result:** cost

**Call shape [`kann_cost`](../ml.lm2#L1374):**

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

**C implementation — source variants:** [kann.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-375) · [kann.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-467)

Source: [kann.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-124) · [LMX adapter: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364) · [kann.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-133) · [LMX adapter: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:133 (kann: kann_cost)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-133) · [LMX adapter: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1364)


<a id="method-capi_bff9290feda377d8"></a>
## `kann_cost_fnn1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `n` | `int` | Number of input/target samples in the supplied dataset. † |
| `x` | `@@float` | Array of pointers to per-sample input feature vectors. † |
| `y` | `@@float` | Array of pointers to per-sample target-output vectors. † |

**LMX result type:** `float`.

```c
float kann_cost_fnn1 ( kann_t * a , int n , float * * x , float * * y )
```

**Native result:** `float`.

**Call shape [`kann_cost_fnn1`](../ml.lm2#L1413):**

```lm2
ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
```

**C implementation:** [kann.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-949)

Source: [kann.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-235) · [LMX adapter: ml.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1403)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:235 (kann: kann_cost_fnn1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-235) · [LMX adapter: ml.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1403)


<a id="method-capi_95ad82ede1496f22"></a>
## `kann_data_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@kann_data_t` | Dataset object containing sample rows, column information, and associated data storage. † |

```c
void kann_data_free ( kann_data_t * d )
```

**Native result:** `void`.

**Call shape [`kann_data_free`](../ml.lm2#L1736):**

```lm2
ml\kann\kann_data_free(input_d)
```

**C implementation:** [kann_data.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-100)

Source: [kann_data.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-16) · [LMX adapter: ml.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1732)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann_data.h:16 (kann: kann_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-16) · [LMX adapter: ml.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1732)


<a id="method-capi_415712e1bf7c85a7"></a>
## `kann_data_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const: @char` | Dataset filename read by the tabular-data loader. † |

**LMX result type:** `@kann_data_t`.

```c
kann_data_t * kann_data_read ( const char * fn )
```

**Native result:** `kann_data_t *`.

**Call shape [`kann_data_read`](../ml.lm2#L471):**

```lm2
ml\kann\kann_data_read(input_fn)
```

**C implementation:** [kann_data.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-15)

Source: [kann_data.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-15) · [LMX adapter: ml.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-466)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann_data.h:15 (kann: kann_data_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=en#line-15) · [LMX adapter: ml.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-466)


<a id="method-capi_7b2e99f701e84da9"></a>
## `kann_delete`

delete a network generated by kann_new() or kann_layer_final()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_delete ( kann_t * a )
```

**Native result:** `void`.

**Call shape [`kann_delete`](../ml.lm2#L1755):**

```lm2
ml\kann\kann_delete(input_a)
```

**C implementation:** [kann.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-135)

Source: [kann.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-96) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:96 (kann: kann_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-96) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)


<a id="method-capi_60df097b606fae6b"></a>
## `kann_delete_unrolled`

delete a network generated by kann_unroll()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_delete_unrolled ( kann_t * a )
```

**Native result:** `void`.

**Call shape [`kann_delete_unrolled`](../ml.lm2#L1761):**

```lm2
ml\kann\kann_delete_unrolled(input_a)
```

**C implementation:** [kann.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-128)

Source: [kann.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-97) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:97 (kann: kann_delete_unrolled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-97) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)


<a id="method-capi_fefcdd6be914f756"></a>
## `kann_eval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `ext_flag` | `uint32_t` | External node flags selecting which graph outputs to evaluate. † |
| `ext_label` | `int` | External node label selecting the requested output. † |

**LMX result type:** `int`.

```c
int kann_eval ( kann_t * a , uint32_t ext_flag , int ext_label )
```

**Native result:** `int`.

**Call shape [`kann_eval`](../ml.lm2#L1466):**

```lm2
ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
```

**C implementation:** [kann.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-192)

Source: [kann.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-135) · [LMX adapter: ml.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1457)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:135 (kann: kann_eval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-135) · [LMX adapter: ml.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1457)


<a id="method-capi_56a585a92fab5895"></a>
## `kann_eval_out`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

**LMX result type:** `int`.

```c
int kann_eval_out ( kann_t * a )
```

**Native result:** `int`.

**Call shape [`kann_eval_out`](../ml.lm2#L1746):**

```lm2
ml\kann\kann_eval_out(input_a)
```

**C implementation — source variants:** [kann.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-427) · [kann.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-468)

Source: [kann.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-136) · [LMX adapter: ml.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1741)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:136 (kann: kann_eval_out)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-136) · [LMX adapter: ml.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1741)


<a id="method-capi_643c4425eaf59884"></a>
## `kann_feed_bind`

Bind float arrays to feed nodes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `ext_flag` | `uint32_t` | required external flags |
| `ext_label` | `int32_t` | required external label |
| `x` | `@@float` | pointers (size equal to the number of matching feed nodes) |

**LMX result type:** `int`.

```c
int kann_feed_bind ( kann_t * a , uint32_t ext_flag , int32_t ext_label , float * * x )
```

**Result:** number of matching feed nodes

**Call shape [`kann_feed_bind`](../ml.lm2#L1484):**

```lm2
ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
```

**C implementation:** [kann.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-162)

Source: [kann.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-112) · [LMX adapter: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471) · [kann.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-122) · [LMX adapter: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:122 (kann: kann_feed_bind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-122) · [LMX adapter: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1471)


<a id="method-capi_52b5d97be6564da2"></a>
## `kann_feed_dim`

Get the size of a feed node, assuming mini-batch size 1

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @kann_t` | network |
| `ext_flag` | `uint32_t` | required external flags |
| `ext_label` | `int32_t` | required external label |

**LMX result type:** `int`.

```c
int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

**Result:** size>=0; -1 if not found; -2 if found multiple

**Call shape [`kann_feed_dim`](../ml.lm2#L951):**

```lm2
ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
```

**C implementation:** [kann.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-172)

Source: [kann.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-162) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940) · [kann.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-171) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:171 (kann: kann_feed_dim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-171) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)


<a id="method-capi_983d53368a84e5ba"></a>
## `kann_find`

Find a node

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @kann_t` | network |
| `ext_flag` | `uint32_t` | required external flags; set to 0 to match all flags |
| `ext_label` | `int32_t` | required external label |

**LMX result type:** `int`.

```c
int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

**Result:** >=0 if found; -1 if not found; -2 if found multiple

**Call shape [`kann_find`](../ml.lm2#L960):**

```lm2
ml\kann\kann_find(input_a input_ext_flag input_ext_label)
```

**C implementation:** [kann.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-153)

Source: [kann.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-151) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940) · [kann.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-160) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:160 (kann: kann_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-160) · [LMX adapter: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-940)


<a id="method-capi_bbe4ad8e3bc846f9"></a>
## `kann_grad_clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thres` | `float` | Euclidean-norm threshold triggering unit-norm rescaling in this implementation. † |
| `n` | `int` | Number of gradient components included in the norm and rescaling. † |
| `g` | `@float` | Gradient vector modified in place when its norm exceeds the threshold. † |

**LMX result type:** `float`.

```c
float kann_grad_clip ( float thres , int n , float * g )
```

**Native result:** `float`.

**Call shape [`kann_grad_clip`](../ml.lm2#L618):**

```lm2
ml\kann\kann_grad_clip(input_thres input_n input_g)
```

**C implementation:** [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

Source: [kann.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-204) · [LMX adapter: ml.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-609) · [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:204 (kann: kann_grad_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-204) · [LMX adapter: ml.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-609)


<a id="method-capi_ebe1036791aff840"></a>
## `kann_layer_conv1d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n_flt` | `int` | Number of convolution filters and output channels. † |
| `k_size` | `int` | Spatial length of the one-dimensional kernel or pooling window. † |
| `stride` | `int` | Step between neighboring one-dimensional convolution or pooling windows. † |
| `pad` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_conv1d ( kad_node_t * in , int n_flt , int k_size , int stride , int pad )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_conv1d`](../ml.lm2#L1197):**

```lm2
ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
```

**C implementation:** [kann.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-756)

Source: [kann.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-215) · [LMX adapter: ml.lm2:1186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1186)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:215 (kann: kann_layer_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-215) · [LMX adapter: ml.lm2:1186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1186)


<a id="method-capi_7d31f94c2ec246a4"></a>
## `kann_layer_conv2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n_flt` | `int` | Number of convolution filters and output channels. † |
| `k_rows` | `int` | Kernel or pooling-window height in spatial elements. † |
| `k_cols` | `int` | Kernel or pooling-window width in spatial elements. † |
| `stride_r` | `int` | Vertical step between neighboring windows. † |
| `stride_c` | `int` | Horizontal step between neighboring windows. † |
| `pad_r` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |
| `pad_c` | `int` | Padding specification for the corresponding spatial dimension, including the library's supported automatic modes. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_conv2d ( kad_node_t * in , int n_flt , int k_rows , int k_cols , int stride_r , int stride_c , int pad_r , int pad_c )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_conv2d`](../ml.lm2#L1237):**

```lm2
ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
```

**C implementation:** [kann.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-749)

Source: [kann.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-214) · [LMX adapter: ml.lm2:1222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1222)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:214 (kann: kann_layer_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-214) · [LMX adapter: ml.lm2:1222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1222)


<a id="method-capi_b375eb2557b3da84"></a>
## `kann_layer_cost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n_out` | `int` | Number of prediction outputs compared with target values. † |
| `cost_type` | `int` | KANN_C_* loss selector, such as binary/multiclass cross-entropy or mean squared error. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_cost ( kad_node_t * t , int n_out , int cost_type )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_cost`](../ml.lm2#L1141):**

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

**C implementation:** [kann.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-763)

Source: [kann.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-216) · [LMX adapter: ml.lm2:1133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1133)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:216 (kann: kann_layer_cost)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-216) · [LMX adapter: ml.lm2:1133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1133)


<a id="method-capi_5937fef36b75437e"></a>
## `kann_layer_dense`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dense ( kad_node_t * in , int n1 )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_dense`](../ml.lm2#L1077):**

```lm2
ml\kann\kann_layer_dense(input_in input_n1)
```

**C implementation:** [kann.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-682)

Source: [kann.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-208) · [LMX adapter: ml.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1070)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:208 (kann: kann_layer_dense)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-208) · [LMX adapter: ml.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1070)


<a id="method-capi_f1ef295ef8008cfc"></a>
## `kann_layer_dense2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@kad_node_p` | Array holding leaf parameter nodes for reuse across constructed layers. † |
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dense2 ( int * offset , kad_node_p * par , kad_node_t * in , int n1 )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_dense2`](../ml.lm2#L1010):**

```lm2
ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
```

**C implementation:** [kann.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-568)

Source: [kann.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-226) · [LMX adapter: ml.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-998)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:226 (kann: kann_layer_dense2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-226) · [LMX adapter: ml.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-998)


<a id="method-capi_9fa3884abd5fdc76"></a>
## `kann_layer_dropout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `r` | `float` | Probability that a unit is dropped in the training branch. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dropout ( kad_node_t * t , float r )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_dropout`](../ml.lm2#L1065):**

```lm2
ml\kann\kann_layer_dropout(input_t input_r)
```

**C implementation:** [kann.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-683)

Source: [kann.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-209) · [LMX adapter: ml.lm2:1058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1058)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:209 (kann: kann_layer_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-209) · [LMX adapter: ml.lm2:1058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1058)


<a id="method-capi_d785943dd9d0e262"></a>
## `kann_layer_dropout2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@kad_node_p` | Array holding leaf parameter nodes for reuse across constructed layers. † |
| `t` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `r` | `float` | Probability that a unit is dropped in the training branch. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dropout2 ( int * offset , kad_node_p * par , kad_node_t * t , float r )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_dropout2`](../ml.lm2#L993):**

```lm2
ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
```

**C implementation:** [kann.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-578)

Source: [kann.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-227) · [LMX adapter: ml.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-981)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:227 (kann: kann_layer_dropout2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-227) · [LMX adapter: ml.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-981)


<a id="method-capi_ddaf17ea1b0d3ae3"></a>
## `kann_layer_gru`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |
| `rnn_flag` | `int` | KANN_RNN_* options for trainable initial hidden state and layer normalization. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_gru ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_gru`](../ml.lm2#L1115):**

```lm2
ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
```

**C implementation:** [kann.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-694)

Source: [kann.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-213) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:213 (kann: kann_layer_gru)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-213) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)


<a id="method-capi_cd5a75817eead49e"></a>
## `kann_layer_gru2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `h0` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `rnn_flag` | `int` | KANN_RNN_* options for trainable initial hidden state and layer normalization. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_gru2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_gru2`](../ml.lm2#L1043):**

```lm2
ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
```

**C implementation:** [kann.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-619)

Source: [kann.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-230) · [LMX adapter: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:230 (kann: kann_layer_gru2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-230) · [LMX adapter: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)


<a id="method-capi_3b7ed1a0529eb21b"></a>
## `kann_layer_input`

common layers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_input ( int n1 )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_input`](../ml.lm2#L491):**

```lm2
ml\kann\kann_layer_input(input_n1)
```

**C implementation:** [kann.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-675)

Source: [kann.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-206) · [LMX adapter: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485) · [kann.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-207) · [LMX adapter: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:207 (kann: kann_layer_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-207) · [LMX adapter: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-485)


<a id="method-capi_51ca3601f1e5b66a"></a>
## `kann_layer_layernorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_layernorm ( kad_node_t * in )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_layernorm`](../ml.lm2#L1568):**

```lm2
ml\kann\kann_layer_layernorm(input_in)
```

**C implementation:** [kann.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-684)

Source: [kann.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-210) · [LMX adapter: ml.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1563)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:210 (kann: kann_layer_layernorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-210) · [LMX adapter: ml.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1563)


<a id="method-capi_a2070c4394c638ea"></a>
## `kann_layer_layernorm2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_layernorm2 ( int * offset , kad_node_t * * par , kad_node_t * in )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_layernorm2`](../ml.lm2#L1025):**

```lm2
ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
```

**C implementation:** [kann.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-586)

Source: [kann.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-228) · [LMX adapter: ml.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1015)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:228 (kann: kann_layer_layernorm2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-228) · [LMX adapter: ml.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1015)


<a id="method-capi_84523910109e65c8"></a>
## `kann_layer_lstm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |
| `rnn_flag` | `int` | KANN_RNN_* options for trainable initial hidden state and layer normalization. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_lstm ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_lstm`](../ml.lm2#L1122):**

```lm2
ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
```

**C implementation:** [kann.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-707)

Source: [kann.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-212) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:212 (kann: kann_layer_lstm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-212) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)


<a id="method-capi_e9efbc4031a6bc95"></a>
## `kann_layer_rnn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |
| `rnn_flag` | `int` | KANN_RNN_* options for trainable initial hidden state and layer normalization. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_rnn ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_rnn`](../ml.lm2#L1129):**

```lm2
ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
```

**C implementation:** [kann.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-686)

Source: [kann.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-211) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:211 (kann: kann_layer_rnn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-211) · [LMX adapter: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1107)


<a id="method-capi_1b39da2d0e0285b7"></a>
## `kann_layer_rnn2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `in` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `h0` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `rnn_flag` | `int` | KANN_RNN_* options for trainable initial hidden state and layer normalization. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_rnn2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_rnn2`](../ml.lm2#L1053):**

```lm2
ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
```

**C implementation:** [kann.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-601)

Source: [kann.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-229) · [LMX adapter: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:229 (kann: kann_layer_rnn2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-229) · [LMX adapter: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1030)


<a id="method-capi_5d66343a2574c3a1"></a>
## `kann_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const: @char` | Serialized model filename; null or a single dash selects standard input. † |

**LMX result type:** `@kann_t`.

```c
kann_t * kann_load ( const char * fn )
```

**Native result:** `kann_t *`.

**Call shape [`kann_load`](../ml.lm2#L480):**

```lm2
ml\kann\kann_load(input_fn)
```

**C implementation:** [kann.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-520)

Source: [kann.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-243) · [LMX adapter: ml.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-475)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:243 (kann: kann_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-243) · [LMX adapter: ml.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-475)


<a id="method-capi_faf96c02ae22a93f"></a>
## `kann_load_fp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `@kann_t`.

```c
kann_t * kann_load_fp ( FILE * fp )
```

**Native result:** `kann_t *`.

**Call shape [`kann_load_fp`](../ml.lm2#L1548):**

```lm2
ml\kann\kann_load_fp(input_fp)
```

**C implementation:** [kann.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-496)

Source: [kann.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-242) · [LMX adapter: ml.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1543)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:242 (kann: kann_load_fp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-242) · [LMX adapter: ml.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1543)


<a id="method-capi_1745e1d1b7d64741"></a>
## `kann_mt`

Enable/disable multi-threading (requiring pthread)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@kann_t` | network |
| `n_threads` | `int` | number of threads; <=1 to completely disable multi-threading |
| `max_batch_size` | `int` | max mini-batch size; shall no smaller than n_threads |

```c
void kann_mt ( kann_t * ann , int n_threads , int max_batch_size )
```

**Native result:** `void`.

**Call shape [`kann_mt`](../ml.lm2#L1398):**

```lm2
ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
```

<details>
<summary>Details from the library documentation</summary>

KANN splits a mini-batch to $n_threads mini-mini-batches and puts each of
them on one thread. So far, only kann_cost() takes the advantage of
multi-threading.

</details>

**C implementation — source variants:** [kann.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-319) · [kann.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-466)

Source: [kann.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-99) · [LMX adapter: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390) · [kann.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-110) · [LMX adapter: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:110 (kann: kann_mt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-110) · [LMX adapter: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1390)


<a id="method-capi_bc4f64cd69969f61"></a>
## `kann_new`

Generate a network from a computational graph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cost` | `@kad_node_t` | cost node (must be a scalar, i.e. cost->n_d==0) |
| `n_rest` | `int` | number of other nodes without predecessors |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kann_t`.

```c
kann_t * kann_new ( kad_node_t * cost , int n_rest , ... )
```

**Result:** network on success, or NULL otherwise

**Call form `kann_new`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

A network must have at least one scalar cost node (i.e. whose n_d==0). It
may optionally contain other cost nodes or output nodes not leading to the
primary cost node.

...     other nodes (of type kad_node_t*) without predecessors

</details>

**C implementation:** [kann.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-59)

Source: [kann.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-69) · [LMX description: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165) · [kann.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-82) · [LMX description: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:82 (kann: kann_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-82) · [LMX description: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-165)


<a id="method-capi_7c10c6d99eb153dc"></a>
## `kann_new_bias`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of entries in the zero-initialized bias vector. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_bias ( int n )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_new_bias`](../ml.lm2#L533):**

```lm2
ml\kann\kann_new_bias(input_n)
```

**C implementation:** [kann.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-671)

Source: [kann.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-221) · [LMX adapter: ml.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-528)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:221 (kann: kann_new_bias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-221) · [LMX adapter: ml.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-528)


<a id="method-capi_8698b6649c673b7d"></a>
## `kann_new_leaf`

flag can be KAD_CONST or KAD_VAR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag` | `uint8_t` | Leaf-node flags selecting trainable variable, constant, or feed behavior. † |
| `x0_01` | `float` | Initial fill value for scalar/vector leaves; higher-dimensional weights use the implementation's scaled random initialization. † |
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_leaf ( uint8_t flag , float x0_01 , int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kann_new_leaf`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-660)

Source: [kann.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-218) · [LMX description: kann_kann.lmx:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-167)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:218 (kann: kann_new_leaf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-218) · [LMX description: kann_kann.lmx:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-167)


<a id="method-capi_bd684aa8ac206336"></a>
## `kann_new_leaf2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@int` | Current index in the reusable parameter-node array; incremented as leaf nodes are reused or created. † |
| `par` | `@kad_node_p` | Array holding leaf parameter nodes for reuse across constructed layers. † |
| `flag` | `uint8_t` | Leaf-node flags selecting trainable variable, constant, or feed behavior. † |
| `x0_01` | `float` | Initial fill value for scalar/vector leaves; higher-dimensional weights use the implementation's scaled random initialization. † |
| `n_d` | `int` | Number of tensor dimensions; zero denotes a scalar. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_leaf2 ( int * offset , kad_node_p * par , uint8_t flag , float x0_01 , int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form `kann_new_leaf2`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-560)

Source: [kann.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-225) · [LMX description: kann_kann.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-168)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:225 (kann: kann_new_leaf2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-225) · [LMX description: kann_kann.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-168)


<a id="method-capi_2d3c75130d9276bc"></a>
## `kann_new_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag` | `uint8_t` | Leaf-node flags selecting trainable variable, constant, or feed behavior. † |
| `x` | `float` | Initial numeric value of the scalar leaf. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_scalar ( uint8_t flag , float x )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_new_scalar`](../ml.lm2#L1496):**

```lm2
ml\kann\kann_new_scalar(input_flag input_x)
```

**C implementation:** [kann.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-668)

Source: [kann.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-219) · [LMX adapter: ml.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:219 (kann: kann_new_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-219) · [LMX adapter: ml.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1489)


<a id="method-capi_14cc94c50803edbc"></a>
## `kann_new_weight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_row` | `int` | Number of rows in the weight matrix. † |
| `n_col` | `int` | Number of columns in the weight matrix. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight ( int n_row , int n_col )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_new_weight`](../ml.lm2#L524):**

```lm2
ml\kann\kann_new_weight(input_n_row input_n_col)
```

**C implementation:** [kann.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-669)

Source: [kann.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-220) · [LMX adapter: ml.lm2:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-518)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:220 (kann: kann_new_weight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-220) · [LMX adapter: ml.lm2:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-518)


<a id="method-capi_871b7681e5076004"></a>
## `kann_new_weight_conv1d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_out` | `int` | Number of output channels in the convolution weights. † |
| `n_in` | `int` | Number of input channels in the convolution weights. † |
| `kernel_len` | `int` | Length of the one-dimensional convolution kernel. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight_conv1d ( int n_out , int n_in , int kernel_len )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_new_weight_conv1d`](../ml.lm2#L514):**

```lm2
ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
```

**C implementation:** [kann.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-673)

Source: [kann.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-223) · [LMX adapter: ml.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-507)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:223 (kann: kann_new_weight_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-223) · [LMX adapter: ml.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-507)


<a id="method-capi_cfa57dfb5e831ff7"></a>
## `kann_new_weight_conv2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_out` | `int` | Number of output channels in the convolution weights. † |
| `n_in` | `int` | Number of input channels in the convolution weights. † |
| `k_row` | `int` | Height of the two-dimensional convolution kernel. † |
| `k_col` | `int` | Width of the two-dimensional convolution kernel. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight_conv2d ( int n_out , int n_in , int k_row , int k_col )
```

**Native result:** `kad_node_t *`.

**Call shape [`kann_new_weight_conv2d`](../ml.lm2#L503):**

```lm2
ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
```

**C implementation:** [kann.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-672)

Source: [kann.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-222) · [LMX adapter: ml.lm2:495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-495)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:222 (kann: kann_new_weight_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-222) · [LMX adapter: ml.lm2:495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-495)


<a id="method-capi_9a5589fb03d23b7d"></a>
## `kann_rnn_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_rnn_end ( kann_t * a )
```

**Native result:** `void`.

**Call shape [`kann_rnn_end`](../ml.lm2#L1766):**

```lm2
ml\kann\kann_rnn_end(input_a)
```

**C implementation:** [kann.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-218)

Source: [kann.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-180) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:180 (kann: kann_rnn_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-180) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)


<a id="method-capi_93e9f7f09fae7151"></a>
## `kann_rnn_start`

Get an RNN ready for continuous feeding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |

```c
void kann_rnn_start ( kann_t * a )
```

**Native result:** `void`.

**Call shape [`kann_rnn_start`](../ml.lm2#L1772):**

```lm2
ml\kann\kann_rnn_start(input_a)
```

**C implementation:** [kann.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-202)

Source: [kann.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-173) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750) · [kann.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-178) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:178 (kann: kann_rnn_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-178) · [LMX adapter: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1750)


<a id="method-capi_a1e473139a105e9e"></a>
## `kann_save`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const: @char` | Destination filename for the serialized network. † |
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_save ( const char * fn , kann_t * ann )
```

**Native result:** `void`.

**Call shape [`kann_save`](../ml.lm2#L604):**

```lm2
ml\kann\kann_save(input_fn input_ann)
```

**C implementation:** [kann.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-488)

Source: [kann.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-241) · [LMX adapter: ml.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-598)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:241 (kann: kann_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-241) · [LMX adapter: ml.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-598)


<a id="method-capi_e91d8b60c0874fc6"></a>
## `kann_save_fp`

model I/O

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_save_fp ( FILE * fp , kann_t * ann )
```

**Native result:** `void`.

**Call shape [`kann_save_fp`](../ml.lm2#L912):**

```lm2
ml\kann\kann_save_fp(input_fp input_ann)
```

<details>
<summary>Details from the library documentation</summary>

********************
** @@IO: model I/O ***
*********************

</details>

**C implementation:** [kann.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-479)

Source: [kann.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-473) · [kann.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-239) · [LMX adapter: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-905) · [kann.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-240) · [LMX adapter: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-905)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:240 (kann: kann_save_fp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-240) · [LMX adapter: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-905)


<a id="method-capi_3889aab2e4cf754a"></a>
## `kann_shuffle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of integer entries to permute. † |
| `s` | `@int` | Integer index array shuffled in place. † |

```c
void kann_shuffle ( int n , int * s )
```

**Native result:** `void`.

**Call shape [`kann_shuffle`](../ml.lm2#L679):**

```lm2
ml\kann\kann_shuffle(input_n input_s)
```

**C implementation:** [kann.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-785)

Source: [kann.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-203) · [LMX adapter: ml.lm2:673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-673)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:203 (kann: kann_shuffle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-203) · [LMX adapter: ml.lm2:673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-673)


<a id="method-capi_13efd091c3c24235"></a>
## `kann_switch`

Switch between training and prediction networks (effective only when there are switch nodes)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `is_train` | `int` | 0 for prediction network and non-zero for training net |

```c
void kann_switch ( kann_t * a , int is_train )
```

**Native result:** `void`.

**Call shape [`kann_switch`](../ml.lm2#L1359):**

```lm2
ml\kann\kann_switch(input_a input_is_train)
```

**C implementation — source variants:** [kann.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-454) · [kann.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-470)

Source: [kann.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-182) · [LMX adapter: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352) · [kann.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-188) · [LMX adapter: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:188 (kann: kann_switch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-188) · [LMX adapter: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1352)


<a id="method-capi_a12f82b2fd77319c"></a>
## `kann_train_fnn1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |
| `lr` | `float` | Learning rate supplied to the training optimizer. † |
| `mini_size` | `int` | Maximum number of samples in one optimizer mini-batch. † |
| `max_epoch` | `int` | Maximum number of full passes through the training data. † |
| `max_drop_streak` | `int` | Number of consecutive non-improving validation epochs allowed before early stopping. † |
| `frac_val` | `float` | Fraction of samples reserved for validation rather than optimizer updates. † |
| `n` | `int` | Number of input/target samples in the supplied dataset. † |
| `_x` | `@@float` | Array of pointers to per-sample input feature vectors. † |
| `_y` | `@@float` | Array of pointers to per-sample target-output vectors. † |

**LMX result type:** `int`.

```c
int kann_train_fnn1 ( kann_t * ann , float lr , int mini_size , int max_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

**Native result:** `int`.

**Call shape [`kann_train_fnn1`](../ml.lm2#L1310):**

```lm2
ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

**C implementation:** [kann.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-944)

Source: [kann.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-234) · [LMX adapter: ml.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1292)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:234 (kann: kann_train_fnn1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-234) · [LMX adapter: ml.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1292)


<a id="method-capi_768441b83edb91f6"></a>
## `kann_train_fnn1b`

operations on network with a single input node and a single output node

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |
| `lr` | `float` | Learning rate supplied to the training optimizer. † |
| `mini_size` | `int` | Maximum number of samples in one optimizer mini-batch. † |
| `max_epoch` | `int` | Maximum number of full passes through the training data. † |
| `min_epoch` | `int` | Epoch threshold before validation-based early stopping is considered. † |
| `max_drop_streak` | `int` | Number of consecutive non-improving validation epochs allowed before early stopping. † |
| `frac_val` | `float` | Fraction of samples reserved for validation rather than optimizer updates. † |
| `n` | `int` | Number of input/target samples in the supplied dataset. † |
| `_x` | `@@float` | Array of pointers to per-sample input feature vectors. † |
| `_y` | `@@float` | Array of pointers to per-sample target-output vectors. † |

**LMX result type:** `int`.

```c
int kann_train_fnn1b ( kann_t * ann , float lr , int mini_size , int max_epoch , int min_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

**Native result:** `int`.

**Call shape [`kann_train_fnn1b`](../ml.lm2#L1335):**

```lm2
ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

<details>
<summary>Details from the library documentation</summary>

*************************************************************
** @@XY: simpler API for network with a single input/output ***
**************************************************************

</details>

**C implementation:** [kann.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-854)

Source: [kann.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-850) · [kann.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-232) · [LMX adapter: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1315) · [kann.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-233) · [LMX adapter: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1315)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:233 (kann: kann_train_fnn1b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-233) · [LMX adapter: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1315)


<a id="method-capi_2d2a5a75d2d58227"></a>
## `kann_unroll`

Unroll an RNN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@kann_t`.

```c
kann_t * kann_unroll ( kann_t * a , ... )
```

**Result:** an unrolled network, or NULL if the network is not an RNN

**Call form `kann_unroll`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-113)

Source: [kann.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-84) · [LMX description: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185) · [kann.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-92) · [LMX description: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:92 (kann: kann_unroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-92) · [LMX description: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=en#line-185)


<a id="method-capi_80de6ae90386b4fc"></a>
## `kann_unroll_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `len` | `@int` | Unroll count for each recurrent pivot in the computation graph. † |

**LMX result type:** `@kann_t`.

```c
kann_t * kann_unroll_array ( kann_t * a , int * len )
```

**Native result:** `kann_t *`.

**Call shape [`kann_unroll_array`](../ml.lm2#L1452):**

```lm2
ml\kann\kann_unroll_array(input_a input_len)
```

**C implementation:** [kann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-104)

Source: [kann.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-94) · [LMX adapter: ml.lm2:1445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1445)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: kann.h:94 (kann: kann_unroll_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=en#line-94) · [LMX adapter: ml.lm2:1445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-1445)
