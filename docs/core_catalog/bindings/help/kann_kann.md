# kann:kann — method reference

Pinned source version: `r557 (Kautodiff r556); pinned snapshot 2025-06-06`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_493263fca773885a"></a>
## `kad_1minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_1minus ( kad_node_t * x )
```

f(x) = 1 - x

**Native result:** `kad_node_t *`.

**Call shape [`kad_1minus`](../ml.lm2#L1637):**

```lm2
ml\kann\kad_1minus(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-121) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_1minus](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)


<a id="method-capi_80dab22db0aeaf31"></a>
## `kad_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )
```

operators taking two operands

**Native result:** `kad_node_t *`.

**Call shape [`kad_add`](../ml.lm2#L1721):**

```lm2
ml\kann\kad_add(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-102) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:147](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L147) · [kautodiff.h:148](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_add](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)


<a id="method-capi_6fc5b2ad9b567664"></a>
## `kad_avg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_avg ( int n , kad_node_t * * x )
```

operators taking an indefinite number of operands (e.g. pooling)

**Native result:** `kad_node_t *`.

**Call shape [`kad_avg`](../ml.lm2#L776):**

```lm2
ml\kann\kad_avg(input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-240)

Source: [kautodiff.h:187](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L187) · [kautodiff.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_avg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)


<a id="method-capi_0d27fe4c69897794"></a>
## `kad_avg1d`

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

1D average pooling

**Native result:** `kad_node_t *`.

**Call shape [`kad_avg1d`](../ml.lm2#L1195):**

```lm2
ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-216)

Source: [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_avg1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)


<a id="method-capi_1f4d7d8662a7a2f8"></a>
## `kad_ce_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )
```

binary cross-entropy for (0,1)

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_bin`](../ml.lm2#L1728):**

```lm2
ml\kann\kad_ce_bin(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-108) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_bin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)


<a id="method-capi_d1db985db8c3b958"></a>
## `kad_ce_bin_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )
```

binary cross-entropy for (-1,1)

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_bin_neg`](../ml.lm2#L1735):**

```lm2
ml\kann\kad_ce_bin_neg(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-109) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_bin_neg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)


<a id="method-capi_a3b11324a4cc9e7e"></a>
## `kad_ce_multi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )
```

multi-class cross-entropy; x is the preidction and y is the truth

**Native result:** `kad_node_t *`.

**Call shape [`kad_ce_multi`](../ml.lm2#L1742):**

```lm2
ml\kann\kad_ce_multi(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-107) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_multi](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)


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

**Call shape [`kad_ce_multi_weighted`](../ml.lm2#L1627):**

```lm2
ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-125)

Source: [kautodiff.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_ce_multi_weighted](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)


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

**Call shape [`kad_check_grad`](../ml.lm2#L818):**

```lm2
ml\kann\kad_check_grad(input_n input_a input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2407)

Source: [kautodiff.h:224](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_check_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)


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

**Call shape [`kad_clone`](../ml.lm2#L852):**

```lm2
ml\kann\kad_clone(input_n input_v input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-698)

Source: [kautodiff.h:140](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)


<a id="method-capi_95a3f31afcb314b8"></a>
## `kad_cmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y^T (column-wise matrix product; i.e. y is transposed)

**Native result:** `kad_node_t *`.

**Call shape [`kad_cmul`](../ml.lm2#L1749):**

```lm2
ml\kann\kad_cmul(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-105) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_cmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)


<a id="method-capi_7e95130378a9b29c"></a>
## `kad_compile`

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

an alternative API to above

**Native result:** `kad_node_t * *`.

**Call form `kad_compile`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-481)

Source: [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_compile](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)


<a id="method-capi_edcf4e1e498559b6"></a>
## `kad_compile_array`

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

Compile/linearize a computational graph

IMPORTANT: kad_node_t::tmp MUST BE set to zero before calling this function

**Result:** list of nodes, of size *n_node

**Call shape [`kad_compile_array`](../ml.lm2#L999):**

```lm2
ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-432)

Source: [kautodiff.c:431](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L431) · [kautodiff.h:89](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L89) · [kautodiff.h:98](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_compile_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)


<a id="method-capi_e381295b3ef30304"></a>
## `kad_concat`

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

concatenate on the axis-th dimension

**Native result:** `kad_node_t *`.

**Call form `kad_concat`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-319)

Source: [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_concat](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)


<a id="method-capi_4f0228f3ef56b3f1"></a>
## `kad_concat_array`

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

the array version of concat

**Native result:** `kad_node_t *`.

**Call shape [`kad_concat_array`](../ml.lm2#L692):**

```lm2
ml\kann\kad_concat_array(input_axis input_n input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-306)

Source: [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_concat_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)


<a id="method-capi_146cd3b48f3751fd"></a>
## `kad_const`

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

a constant; no gradients computed; not unrolled

**Native result:** `kad_node_t *`.

**Call form `kad_const`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-43)

Source: [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)


<a id="method-capi_7b3d5a05d701bded"></a>
## `kad_conv1d`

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

1D convolution with weight flipped

**Native result:** `kad_node_t *`.

**Call shape [`kad_conv1d`](../ml.lm2#L1301):**

```lm2
ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-194)

Source: [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)


<a id="method-capi_8a9b2a5916660091"></a>
## `kad_conv2d`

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

2D convolution with weight matrix flipped

**Native result:** `kad_node_t *`.

**Call shape [`kad_conv2d`](../ml.lm2#L1322):**

```lm2
ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-163)

Source: [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)


<a id="method-capi_7acc2c90845727a8"></a>
## `kad_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `a` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

```c
void kad_delete ( int n , kad_node_t * * a )
```

deallocate a compiled/linearized graph

*********************************
Miscellaneous on compiled graphs *
**********************************

**Native result:** `void`.

**Call shape [`kad_delete`](../ml.lm2#L746):**

```lm2
ml\kann\kad_delete(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-500)

Source: [kautodiff.c:496](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L496) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)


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

**Call shape [`kad_drand`](../ml.lm2#L1570):**

```lm2
ml\kann\kad_drand(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1036)

Source: [kautodiff.h:217](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_drand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)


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

**Call shape [`kad_drand_normal`](../ml.lm2#L1575):**

```lm2
ml\kann\kad_drand_normal(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1043)

Source: [kautodiff.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_drand_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)


<a id="method-capi_8e7c0206ace0253f"></a>
## `kad_dropout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `r` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )
```

dropout at rate r

******* Sampling related *********

**Native result:** `kad_node_t *`.

**Call shape [`kad_dropout`](../ml.lm2#L1709):**

```lm2
ml\kann\kad_dropout(input_x input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-275)

Source: [kautodiff.c:273](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L273) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)


<a id="method-capi_c064cb719c5aec17"></a>
## `kad_eval_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `@@kad_node_t` | list of nodes |
| `from` | `int` | compute the value at this node, 0<=from<n |

**LMX result type:** `const_float_ptr`.

```c
const float * kad_eval_at ( int n , kad_node_t * * a , int from )
```

Compute the value at a node

**Result:** a pointer to the value (pointing to kad_node_t::x, so don't call
free() on it!)

**Call shape [`kad_eval_at`](../ml.lm2#L806):**

```lm2
ml\kann\kad_eval_at(input_n input_a input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-564)

Source: [kautodiff.h:103](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L103) · [kautodiff.h:113](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_eval_at](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)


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

**Call shape [`kad_eval_marked`](../ml.lm2#L752):**

```lm2
ml\kann\kad_eval_marked(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-554)

Source: [kautodiff.h:115](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_eval_marked](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)


<a id="method-capi_e09e074b7201c279"></a>
## `kad_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_exp ( kad_node_t * x )
```

f(x) = exp(x)

**Native result:** `kad_node_t *`.

**Call shape [`kad_exp`](../ml.lm2#L1643):**

```lm2
ml\kann\kad_exp(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-115) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_exp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)


<a id="method-capi_e4fc1ecd376b769e"></a>
## `kad_feed`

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

an input/output; no gradients computed; unrolled

**Native result:** `kad_node_t *`.

**Call form `kad_feed`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-51)

Source: [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_feed](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)


<a id="method-capi_bf54fd4d9e028445"></a>
## `kad_grad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `@@kad_node_t` | list of nodes |
| `from` | `int` | the function node; must be a scalar (compute \nabla a[from]) |

```c
void kad_grad ( int n , kad_node_t * * a , int from )
```

Compute gradient

**Native result:** `void`.

**Call shape [`kad_grad`](../ml.lm2#L826):**

```lm2
ml\kann\kad_grad(input_n input_a input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-573)

Source: [kautodiff.h:118](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L118) · [kautodiff.h:125](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)


<a id="method-capi_7ad113e4ebee4519"></a>
## `kad_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
static int kad_len ( const kad_node_t * p )
```

**Native result:** `int`.

**Call shape [`kad_len`](../ml.lm2#L1604):**

```lm2
ml\kann\kad_len(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=en#line-239)

Source: [kautodiff.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_len](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)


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

**Call shape [`kad_load`](../ml.lm2#L923):**

```lm2
ml\kann\kad_load(input_fp input__n_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-654)

Source: [kautodiff.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)


<a id="method-capi_72358cb238599186"></a>
## `kad_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_log ( kad_node_t * x )
```

f(x) = log(x)

**Native result:** `kad_node_t *`.

**Call shape [`kad_log`](../ml.lm2#L1649):**

```lm2
ml\kann\kad_log(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-114) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_log](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)


<a id="method-capi_16dff0fed62da5a2"></a>
## `kad_matmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (general matrix product)

**Native result:** `kad_node_t *`.

**Call shape [`kad_matmul`](../ml.lm2#L1756):**

```lm2
ml\kann\kad_matmul(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-106) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_matmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)


<a id="method-capi_817b4b6b9a439cb7"></a>
## `kad_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_max ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = max{x_1,...,x_n} (max pooling)

**Native result:** `kad_node_t *`.

**Call shape [`kad_max`](../ml.lm2#L783):**

```lm2
ml\kann\kad_max(input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-241)

Source: [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)


<a id="method-capi_555b84f912adce3d"></a>
## `kad_max1d`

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

1D max pooling

**Native result:** `kad_node_t *`.

**Call shape [`kad_max1d`](../ml.lm2#L1204):**

```lm2
ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-205)

Source: [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)


<a id="method-capi_b7b6ab957e334eed"></a>
## `kad_max2d`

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

2D max pooling

**Native result:** `kad_node_t *`.

**Call shape [`kad_max2d`](../ml.lm2#L1245):**

```lm2
ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-174)

Source: [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_max2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)


<a id="method-capi_397d0229a9f7e297"></a>
## `kad_mse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )
```

loss functions; output scalar

**Native result:** `kad_node_t *`.

**Call shape [`kad_mse`](../ml.lm2#L1763):**

```lm2
ml\kann\kad_mse(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-110) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:155](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L155) · [kautodiff.h:156](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_mse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)


<a id="method-capi_ce1f500ab4ff820d"></a>
## `kad_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (generalized element-wise product)

**Native result:** `kad_node_t *`.

**Call shape [`kad_mul`](../ml.lm2#L1770):**

```lm2
ml\kann\kad_mul(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-104) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_mul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)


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

**Call shape [`kad_n_pivots`](../ml.lm2#L735):**

```lm2
ml\kann\kad_n_pivots(input_n_v input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-785)

Source: [kautodiff.h:138](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_n_pivots](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)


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

**Call shape [`kad_print_graph`](../ml.lm2#L911):**

```lm2
ml\kann\kad_print_graph(input_fp input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2369)

Source: [kautodiff.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_print_graph](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)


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

**Call shape [`kad_rand`](../ml.lm2#L1584):**

```lm2
ml\kann\kad_rand(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1034)

Source: [kautodiff.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_rand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)


<a id="method-capi_b47aaf864360e49c"></a>
## `kad_reduce_mean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )
```

tf.reduce_mean(x, axis)

**Native result:** `kad_node_t *`.

**Call shape [`kad_reduce_mean`](../ml.lm2#L1108):**

```lm2
ml\kann\kad_reduce_mean(input_x input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-271)

Source: [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reduce_mean](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)


<a id="method-capi_5fdf576e49f0284d"></a>
## `kad_reduce_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `axis` | `int` | Tensor dimension along which the selected graph operation acts. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )
```

dimension reduction

**Native result:** `kad_node_t *`.

**Call shape [`kad_reduce_sum`](../ml.lm2#L1115):**

```lm2
ml\kann\kad_reduce_sum(input_x input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-270)

Source: [kautodiff.h:193](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L193) · [kautodiff.h:194](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reduce_sum](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)


<a id="method-capi_e3ace1753ea180a3"></a>
## `kad_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_relu ( kad_node_t * x )
```

f(x) = max{0,x} (element-wise rectifier, aka ReLU)

**Native result:** `kad_node_t *`.

**Call shape [`kad_relu`](../ml.lm2#L1655):**

```lm2
ml\kann\kad_relu(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-120) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: kann: kad_relu](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)


<a id="method-capi_4073921fff24b830"></a>
## `kad_reshape`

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

reshape; similar behavior to TensorFlow's reshape()

**Native result:** `kad_node_t *`.

**Call shape [`kad_reshape`](../ml.lm2#L1284):**

```lm2
ml\kann\kad_reshape(input_x input_n_d input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-333)

Source: [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reshape](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)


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

**Call shape [`kad_reverse`](../ml.lm2#L1121):**

```lm2
ml\kann\kad_reverse(input_x input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-346)

Source: [kautodiff.h:202](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_reverse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)


<a id="method-capi_7ebca89b3babe0f7"></a>
## `kad_rng`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * kad_rng ( void )
```

random number generator

**Native result:** `void *`.

**Call shape [`kad_rng`](../ml.lm2#L1552):**

```lm2
ml\kann\kad_rng()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kautodiff.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1025)

Source: [kautodiff.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L213) · [kautodiff.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_rng](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)


<a id="method-capi_b54805fbdc7aaa3a"></a>
## `kad_sample_normal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sample_normal ( kad_node_t * x )
```

f(x) = x * r, where r is drawn from a standard normal distribution

**Native result:** `kad_node_t *`.

**Call shape [`kad_sample_normal`](../ml.lm2#L1661):**

```lm2
ml\kann\kad_sample_normal(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-283)

Source: [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sample_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)


<a id="method-capi_8ca04975c53f90b0"></a>
## `kad_save`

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

graph I/O

**Native result:** `int`.

**Call shape [`kad_save`](../ml.lm2#L899):**

```lm2
ml\kann\kad_save(input_fp input_n_node input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-644)

Source: [kautodiff.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L209) · [kautodiff.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)


<a id="method-capi_f5acc2ba3448dc12"></a>
## `kad_saxpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of vector elements in y += a*x. † |
| `a` | `float` | Scalar multiplier of x in y += a*x. † |
| `x` | `const_float_ptr` | Input vector added after multiplication by a. † |
| `y` | `@float` | Vector updated in place by adding a*x. † |

```c
void kad_saxpy ( int n , float a , const float * x , float * y )
```

**Native result:** `void`.

**Call shape [`kad_saxpy`](../ml.lm2#L677):**

```lm2
ml\kann\kad_saxpy(input_n input_a input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-941)

Source: [kautodiff.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_saxpy](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)


<a id="method-capi_9edc40f460c113ad"></a>
## `kad_select`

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

f(x_1,...,x_n;i) = x_i (select pooling; -1 for the last)

**Native result:** `kad_node_t *`.

**Call shape [`kad_select`](../ml.lm2#L866):**

```lm2
ml\kann\kad_select(input_n input_x input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-244)

Source: [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_select](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)


<a id="method-capi_eef0bca8b0e898ae"></a>
## `kad_sigm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sigm ( kad_node_t * x )
```

f(x) = 1/(1+exp(-x)) (element-wise sigmoid)

**Native result:** `kad_node_t *`.

**Call shape [`kad_sigm`](../ml.lm2#L1667):**

```lm2
ml\kann\kad_sigm(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-118) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sigm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)


<a id="method-capi_bd040247e2c7073a"></a>
## `kad_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sin ( kad_node_t * x )
```

f(x) = sin(x)

**Native result:** `kad_node_t *`.

**Call shape [`kad_sin`](../ml.lm2#L1673):**

```lm2
ml\kann\kad_sin(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-116) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)


<a id="method-capi_487e691987a71e0b"></a>
## `kad_size_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@kad_node_t_ptr_const` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_size_const ( int n , kad_node_t * const * v )
```

total size of all constants

**Native result:** `int`.

**Call shape [`kad_size_const`](../ml.lm2#L716):**

```lm2
ml\kann\kad_size_const(input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-522)

Source: [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_size_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)


<a id="method-capi_227a6b14a1d4413d"></a>
## `kad_size_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of nodes in the compiled computation graph. † |
| `v` | `@kad_node_t_ptr_const` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `int`.

```c
int kad_size_var ( int n , kad_node_t * const * v )
```

miscellaneous operations on a compiled graph

**Native result:** `int`.

**Call shape [`kad_size_var`](../ml.lm2#L723):**

```lm2
ml\kann\kad_size_var(input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-513)

Source: [kautodiff.h:205](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L205) · [kautodiff.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_size_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)


<a id="method-capi_dd6ecbf6637bcea5"></a>
## `kad_slice`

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

special operators

******* Miscellaneous *********

**Native result:** `kad_node_t *`.

**Call shape [`kad_slice`](../ml.lm2#L1179):**

```lm2
ml\kann\kad_slice(input_x input_axis input_start input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-293)

Source: [kautodiff.c:291](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L291) · [kautodiff.h:197](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L197) · [kautodiff.h:198](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_slice](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)


<a id="method-capi_fb101f6e5bfe5032"></a>
## `kad_softmax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_softmax ( kad_node_t * x )
```

f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

**Native result:** `kad_node_t *`.

**Call shape [`kad_softmax`](../ml.lm2#L1679):**

```lm2
ml\kann\kad_softmax(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-122) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_softmax](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)


<a id="method-capi_9124310967e14942"></a>
## `kad_square`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_square ( kad_node_t * x )
```

operators taking one operand

**Native result:** `kad_node_t *`.

**Call shape [`kad_square`](../ml.lm2#L1685):**

```lm2
ml\kann\kad_square(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-117) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:174](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L174) · [kautodiff.h:175](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_square](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)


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

**Call shape [`kad_srand`](../ml.lm2#L946):**

```lm2
ml\kann\kad_srand(input_d input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-1017)

Source: [kautodiff.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_srand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)


<a id="method-capi_d2bdf71a24b82150"></a>
## `kad_stack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `x` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_stack ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = [x_1,...,x_n] (stack pooling)

**Native result:** `kad_node_t *`.

**Call shape [`kad_stack`](../ml.lm2#L790):**

```lm2
ml\kann\kad_stack(input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-242)

Source: [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_stack](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)


<a id="method-capi_6b5aa5f227feafa6"></a>
## `kad_stdnorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_stdnorm ( kad_node_t * x )
```

layer normalization; applied to the last dimension

**Native result:** `kad_node_t *`.

**Call shape [`kad_stdnorm`](../ml.lm2#L1691):**

```lm2
ml\kann\kad_stdnorm(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-123) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_stdnorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)


<a id="method-capi_1bba56aa1b23597c"></a>
## `kad_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |
| `y` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x - y (generalized element-wise subtraction)

**Native result:** `kad_node_t *`.

**Call shape [`kad_sub`](../ml.lm2#L1777):**

```lm2
ml\kann\kad_sub(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-103) · [macro body: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-100)

Source: [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sub](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)


<a id="method-capi_d11d46cdc06bf60e"></a>
## `kad_switch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of operand nodes supplied to this multi-input graph operation. † |
| `p` | `@@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_switch ( int n , kad_node_t * * p )
```

manually (as a hyperparameter) choose one input, default to 0

**Native result:** `kad_node_t *`.

**Call shape [`kad_switch`](../ml.lm2#L764):**

```lm2
ml\kann\kad_switch(input_n input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-357)

Source: [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)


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

**Call shape [`kad_sync_dim`](../ml.lm2#L839):**

```lm2
ml\kann\kad_sync_dim(input_n input_v input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-401)

Source: [kautodiff.h:116](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_sync_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)


<a id="method-capi_93e5cb805bbdc6a6"></a>
## `kad_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@kad_node_t` | Node in the automatic-differentiation computation graph. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kad_tanh ( kad_node_t * x )
```

f(x) = (1-exp(-2x)) / (1+exp(-2x)) (element-wise tanh)

**Native result:** `kad_node_t *`.

**Call shape [`kad_tanh`](../ml.lm2#L1697):**

```lm2
ml\kann\kad_tanh(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [kautodiff.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-119) · [macro body: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-112)

Source: [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_tanh](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)


<a id="method-capi_19befc21ee3d9778"></a>
## `kad_trap_fe`

### Arguments

No arguments.

```c
void kad_trap_fe ( void )
```

debugging routines

***********************
** Debugging routines ***
************************

**Native result:** `void`.

**Call shape [`kad_trap_fe`](../ml.lm2#L1560):**

```lm2
ml\kann\kad_trap_fe()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kautodiff.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-2362)

Source: [kautodiff.c:2358](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L2358) · [kautodiff.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L221) · [kautodiff.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_trap_fe](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)


<a id="method-capi_d66a0ee11268cb80"></a>
## `kad_unroll`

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

Unroll a recurrent computation graph

**Result:** list of nodes in the unrolled graph

**Call shape [`kad_unroll`](../ml.lm2#L884):**

```lm2
ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kautodiff.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-793)

Source: [kautodiff.h:127](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L127) · [kautodiff.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)


<a id="method-capi_4955583869d30c7f"></a>
## `kad_var`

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

define a variable, a constant or a feed (placeholder in TensorFlow)

**Native result:** `kad_node_t *`.

**Call form `kad_var`:** variadic arguments require a finite typed specialization

**C implementation:** [kautodiff.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=en#line-59)

Source: [kautodiff.h:142](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L142) · [kautodiff.h:143](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kad_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)


<a id="method-capi_08c8ddbefc4d01b5"></a>
## `kann_RMSprop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | number of variables |
| `h0` | `float` | learning rate |
| `h` | `const_float_ptr` | per-variable learning rate; NULL if not applicable |
| `decay` | `float` | RMSprop decay; use 0.9 if unsure |
| `g` | `const_float_ptr` | gradient, of size n |
| `t` | `@float` | variables to change |
| `r` | `@float` | memory, of size n |

```c
void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )
```

RMSprop update

************************
** @@MIN: minimization ***
*************************

**Native result:** `void`.

**Call shape [`kann_RMSprop`](../ml.lm2#L662):**

```lm2
ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-802) · [kann.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-826)

Source: [kann.c:795](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L795) · [kann.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L190) · [kann.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_RMSprop](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)


<a id="method-capi_b195ba9b508e75b0"></a>
## `kann_apply1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `x` | `@float` | Input feature vector for one sample. † |

**LMX result type:** `const_float_ptr`.

```c
const float * kann_apply1 ( kann_t * a , float * x )
```

**Native result:** `const float *`.

**Call shape [`kann_apply1`](../ml.lm2#L1470):**

```lm2
ml\kann\kann_apply1(input_a input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-989)

Source: [kann.h:237](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_apply1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)


<a id="method-capi_e213f6a3d82e06a9"></a>
## `kann_apply1_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |
| `x` | `@float` | Input feature vector for one sample. † |
| `ext_flag` | `int` | External node flags selecting which graph outputs to evaluate. † |
| `ext_label` | `int` | External node label selecting the requested output. † |

**LMX result type:** `const_float_ptr`.

```c
const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )
```

**Native result:** `const float *`.

**Call shape [`kann_apply1_to`](../ml.lm2#L1486):**

```lm2
ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-978)

Source: [kann.h:236](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_apply1_to](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)


<a id="method-capi_20ff420784bebd54"></a>
## `kann_class_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_kann_t` | Neural-network model managed by KANN. † |
| `base` | `@int` | Receives the number of classification decisions counted when calculating the error total. † |

**LMX result type:** `int`.

```c
int kann_class_error ( const kann_t * ann , int * base )
```

**Native result:** `int`.

**Call shape [`kann_class_error`](../ml.lm2#L958):**

```lm2
ml\kann\kann_class_error(input_ann input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-442) · [kann.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-469)

Source: [kann.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_class_error](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)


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

**Call shape [`kann_clone`](../ml.lm2#L1389):**

```lm2
ml\kann\kann_clone(input_a input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-94)

Source: [kann.h:95](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)


<a id="method-capi_82c432d9de452161"></a>
## `kann_copy_mt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `mbs` | `int` | mini-batch size; use kad_sync_dim(a->n, a->v, -1) for robustness to RNN |
| `i` | `int` | node ID |

```c
void kann_copy_mt ( kann_t * a , int mbs , int i )
```

Copy internal values back to a node

In the multi-threading mode, node values are stored in kann_t::mt but not in
each node. This function copies values back to a specified node.

**Native result:** `void`.

**Call shape [`kann_copy_mt`](../ml.lm2#L1429):**

```lm2
ml\kann\kann_copy_mt(input_a input_mbs input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-409)

Source: [kann.h:139](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L139) · [kann.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_copy_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)


<a id="method-capi_1fe190d17f88d382"></a>
## `kann_cost`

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

Compute the cost and optionally gradients

**Result:** cost

**Call shape [`kann_cost`](../ml.lm2#L1416):**

```lm2
ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-375) · [kann.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-467)

Source: [kann.h:124](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L124) · [kann.h:133](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)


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

**Call shape [`kann_cost_fnn1`](../ml.lm2#L1458):**

```lm2
ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-949)

Source: [kann.h:235](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_cost_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)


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

**Call shape [`kann_data_free`](../ml.lm2#L1786):**

```lm2
ml\kann\kann_data_free(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann_data.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-100)

Source: [kann_data.h:16](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_data_free](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)


<a id="method-capi_415712e1bf7c85a7"></a>
## `kann_data_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const_char_ptr` | Dataset filename read by the tabular-data loader. † |

**LMX result type:** `@kann_data_t`.

```c
kann_data_t * kann_data_read ( const char * fn )
```

**Native result:** `kann_data_t *`.

**Call shape [`kann_data_read`](../ml.lm2#L477):**

```lm2
ml\kann\kann_data_read(input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann_data.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=en#line-15)

Source: [kann_data.h:15](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_data_read](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)


<a id="method-capi_7b2e99f701e84da9"></a>
## `kann_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_delete ( kann_t * a )
```

delete a network generated by kann_new() or kann_layer_final()

**Native result:** `void`.

**Call shape [`kann_delete`](../ml.lm2#L1805):**

```lm2
ml\kann\kann_delete(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-135)

Source: [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)


<a id="method-capi_60df097b606fae6b"></a>
## `kann_delete_unrolled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_delete_unrolled ( kann_t * a )
```

delete a network generated by kann_unroll()

**Native result:** `void`.

**Call shape [`kann_delete_unrolled`](../ml.lm2#L1811):**

```lm2
ml\kann\kann_delete_unrolled(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-128)

Source: [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_delete_unrolled](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)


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

**Call shape [`kann_eval`](../ml.lm2#L1512):**

```lm2
ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-192)

Source: [kann.h:135](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_eval](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)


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

**Call shape [`kann_eval_out`](../ml.lm2#L1796):**

```lm2
ml\kann\kann_eval_out(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-427) · [kann.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-468)

Source: [kann.h:136](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_eval_out](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)


<a id="method-capi_643c4425eaf59884"></a>
## `kann_feed_bind`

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

Bind float arrays to feed nodes

**Result:** number of matching feed nodes

**Call shape [`kann_feed_bind`](../ml.lm2#L1530):**

```lm2
ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-162)

Source: [kann.h:112](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L112) · [kann.h:122](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_feed_bind](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)


<a id="method-capi_52b5d97be6564da2"></a>
## `kann_feed_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_kann_t` | network |
| `ext_flag` | `uint32_t` | required external flags |
| `ext_label` | `int32_t` | required external label |

**LMX result type:** `int`.

```c
int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Get the size of a feed node, assuming mini-batch size 1

**Result:** size>=0; -1 if not found; -2 if found multiple

**Call shape [`kann_feed_dim`](../ml.lm2#L974):**

```lm2
ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-172)

Source: [kann.h:162](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L162) · [kann.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_feed_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)


<a id="method-capi_983d53368a84e5ba"></a>
## `kann_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_kann_t` | network |
| `ext_flag` | `uint32_t` | required external flags; set to 0 to match all flags |
| `ext_label` | `int32_t` | required external label |

**LMX result type:** `int`.

```c
int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Find a node

**Result:** >=0 if found; -1 if not found; -2 if found multiple

**Call shape [`kann_find`](../ml.lm2#L983):**

```lm2
ml\kann\kann_find(input_a input_ext_flag input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-153)

Source: [kann.h:151](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L151) · [kann.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_find](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)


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

**Call shape [`kann_grad_clip`](../ml.lm2#L640):**

```lm2
ml\kann\kann_grad_clip(input_thres input_n input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-837)

Source: [kann.h:204](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204) · [kann.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kann/kann.c#L837)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_grad_clip](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204)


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

**Call shape [`kann_layer_conv1d`](../ml.lm2#L1222):**

```lm2
ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-756)

Source: [kann.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)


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

**Call shape [`kann_layer_conv2d`](../ml.lm2#L1269):**

```lm2
ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-749)

Source: [kann.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)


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

**Call shape [`kann_layer_cost`](../ml.lm2#L1162):**

```lm2
ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-763)

Source: [kann.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)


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

**Call shape [`kann_layer_dense`](../ml.lm2#L1096):**

```lm2
ml\kann\kann_layer_dense(input_in input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-682)

Source: [kann.h:208](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dense](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)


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

**Call shape [`kann_layer_dense2`](../ml.lm2#L1031):**

```lm2
ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-568)

Source: [kann.h:226](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dense2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)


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

**Call shape [`kann_layer_dropout`](../ml.lm2#L1084):**

```lm2
ml\kann\kann_layer_dropout(input_t input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-683)

Source: [kann.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)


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

**Call shape [`kann_layer_dropout2`](../ml.lm2#L1015):**

```lm2
ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-578)

Source: [kann.h:227](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_dropout2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)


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

**Call shape [`kann_layer_gru`](../ml.lm2#L1135):**

```lm2
ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-694)

Source: [kann.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_gru](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)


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

**Call shape [`kann_layer_gru2`](../ml.lm2#L1063):**

```lm2
ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-619)

Source: [kann.h:230](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_gru2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)


<a id="method-capi_3b7ed1a0529eb21b"></a>
## `kann_layer_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n1` | `int` | Number of units in the created input, dense, or recurrent layer. † |

**LMX result type:** `@kad_node_t`.

```c
kad_node_t * kann_layer_input ( int n1 )
```

common layers

**Native result:** `kad_node_t *`.

**Call shape [`kann_layer_input`](../ml.lm2#L517):**

```lm2
ml\kann\kann_layer_input(input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-675)

Source: [kann.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L206) · [kann.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_input](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)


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

**Call shape [`kann_layer_layernorm`](../ml.lm2#L1614):**

```lm2
ml\kann\kann_layer_layernorm(input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-684)

Source: [kann.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_layernorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)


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

**Call shape [`kann_layer_layernorm2`](../ml.lm2#L1045):**

```lm2
ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-586)

Source: [kann.h:228](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_layernorm2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)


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

**Call shape [`kann_layer_lstm`](../ml.lm2#L1142):**

```lm2
ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-707)

Source: [kann.h:212](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_lstm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)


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

**Call shape [`kann_layer_rnn`](../ml.lm2#L1149):**

```lm2
ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-686)

Source: [kann.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_rnn](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)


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

**Call shape [`kann_layer_rnn2`](../ml.lm2#L1072):**

```lm2
ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-601)

Source: [kann.h:229](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_layer_rnn2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)


<a id="method-capi_5d66343a2574c3a1"></a>
## `kann_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const_char_ptr` | Serialized model filename; null or a single dash selects standard input. † |

**LMX result type:** `@kann_t`.

```c
kann_t * kann_load ( const char * fn )
```

**Native result:** `kann_t *`.

**Call shape [`kann_load`](../ml.lm2#L486):**

```lm2
ml\kann\kann_load(input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-520)

Source: [kann.h:243](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)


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

**Call shape [`kann_load_fp`](../ml.lm2#L1594):**

```lm2
ml\kann\kann_load_fp(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-496)

Source: [kann.h:242](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_load_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)


<a id="method-capi_1745e1d1b7d64741"></a>
## `kann_mt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@kann_t` | network |
| `n_threads` | `int` | number of threads; <=1 to completely disable multi-threading |
| `max_batch_size` | `int` | max mini-batch size; shall no smaller than n_threads |

```c
void kann_mt ( kann_t * ann , int n_threads , int max_batch_size )
```

Enable/disable multi-threading (requiring pthread)

KANN splits a mini-batch to $n_threads mini-mini-batches and puts each of
them on one thread. So far, only kann_cost() takes the advantage of
multi-threading.

**Native result:** `void`.

**Call shape [`kann_mt`](../ml.lm2#L1442):**

```lm2
ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-319) · [kann.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-466)

Source: [kann.h:99](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L99) · [kann.h:110](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)


<a id="method-capi_bc4f64cd69969f61"></a>
## `kann_new`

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

Generate a network from a computational graph

A network must have at least one scalar cost node (i.e. whose n_d==0). It
may optionally contain other cost nodes or output nodes not leading to the
primary cost node.

...     other nodes (of type kad_node_t*) without predecessors

**Result:** network on success, or NULL otherwise

**Call form `kann_new`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-59)

Source: [kann.h:69](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L69) · [kann.h:82](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)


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

**Call shape [`kann_new_bias`](../ml.lm2#L565):**

```lm2
ml\kann\kann_new_bias(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-671)

Source: [kann.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_bias](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)


<a id="method-capi_8698b6649c673b7d"></a>
## `kann_new_leaf`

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

flag can be KAD_CONST or KAD_VAR

**Native result:** `kad_node_t *`.

**Call form `kann_new_leaf`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-660)

Source: [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_leaf](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)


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

Source: [kann.h:225](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_leaf2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)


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

**Call shape [`kann_new_scalar`](../ml.lm2#L1542):**

```lm2
ml\kann\kann_new_scalar(input_flag input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-668)

Source: [kann.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_scalar](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)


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

**Call shape [`kann_new_weight`](../ml.lm2#L556):**

```lm2
ml\kann\kann_new_weight(input_n_row input_n_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-669)

Source: [kann.h:220](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)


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

**Call shape [`kann_new_weight_conv1d`](../ml.lm2#L545):**

```lm2
ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-673)

Source: [kann.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)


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

**Call shape [`kann_new_weight_conv2d`](../ml.lm2#L532):**

```lm2
ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-672)

Source: [kann.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_new_weight_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)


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

**Call shape [`kann_rnn_end`](../ml.lm2#L1816):**

```lm2
ml\kann\kann_rnn_end(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-218)

Source: [kann.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_rnn_end](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)


<a id="method-capi_93e9f7f09fae7151"></a>
## `kann_rnn_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |

```c
void kann_rnn_start ( kann_t * a )
```

Get an RNN ready for continuous feeding

**Native result:** `void`.

**Call shape [`kann_rnn_start`](../ml.lm2#L1822):**

```lm2
ml\kann\kann_rnn_start(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-202)

Source: [kann.h:173](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L173) · [kann.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_rnn_start](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)


<a id="method-capi_a1e473139a105e9e"></a>
## `kann_save`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const_char_ptr` | Destination filename for the serialized network. † |
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_save ( const char * fn , kann_t * ann )
```

**Native result:** `void`.

**Call shape [`kann_save`](../ml.lm2#L626):**

```lm2
ml\kann\kann_save(input_fn input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-488)

Source: [kann.h:241](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)


<a id="method-capi_e91d8b60c0874fc6"></a>
## `kann_save_fp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `ann` | `@kann_t` | Neural-network model managed by KANN. † |

```c
void kann_save_fp ( FILE * fp , kann_t * ann )
```

model I/O

********************
** @@IO: model I/O ***
*********************

**Native result:** `void`.

**Call shape [`kann_save_fp`](../ml.lm2#L935):**

```lm2
ml\kann\kann_save_fp(input_fp input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-479)

Source: [kann.c:473](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L473) · [kann.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L239) · [kann.h:240](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_save_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)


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

**Call shape [`kann_shuffle`](../ml.lm2#L703):**

```lm2
ml\kann\kann_shuffle(input_n input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-785)

Source: [kann.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_shuffle](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)


<a id="method-capi_13efd091c3c24235"></a>
## `kann_switch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@kann_t` | network |
| `is_train` | `int` | 0 for prediction network and non-zero for training net |

```c
void kann_switch ( kann_t * a , int is_train )
```

Switch between training and prediction networks (effective only when there are switch nodes)

**Native result:** `void`.

**Call shape [`kann_switch`](../ml.lm2#L1400):**

```lm2
ml\kann\kann_switch(input_a input_is_train)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [kann.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-454) · [kann.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-470)

Source: [kann.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L182) · [kann.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)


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

**Call shape [`kann_train_fnn1`](../ml.lm2#L1348):**

```lm2
ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-944)

Source: [kann.h:234](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_train_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)


<a id="method-capi_768441b83edb91f6"></a>
## `kann_train_fnn1b`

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

operations on network with a single input node and a single output node

*************************************************************
** @@XY: simpler API for network with a single input/output ***
**************************************************************

**Native result:** `int`.

**Call shape [`kann_train_fnn1b`](../ml.lm2#L1377):**

```lm2
ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-854)

Source: [kann.c:850](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L850) · [kann.h:232](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L232) · [kann.h:233](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_train_fnn1b](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)


<a id="method-capi_2d2a5a75d2d58227"></a>
## `kann_unroll`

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

Unroll an RNN

**Result:** an unrolled network, or NULL if the network is not an RNN

**Call form `kann_unroll`:** variadic arguments require a finite typed specialization

**C implementation:** [kann.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-113)

Source: [kann.h:84](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L84) · [kann.h:92](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)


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

**Call shape [`kann_unroll_array`](../ml.lm2#L1498):**

```lm2
ml\kann\kann_unroll_array(input_a input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=en#line-104)

Source: [kann.h:94](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: kann: kann_unroll_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)
