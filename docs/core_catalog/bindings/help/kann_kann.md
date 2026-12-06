# kann:kann — method reference

Pinned source version: `r557 (Kautodiff r556); pinned snapshot 2025-06-06`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_493263fca773885a"></a>
## `kad_1minus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_1minus ( kad_node_t * x )
```

f(x) = 1 - x

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_1minus(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180) · [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)


<a id="method-capi_80dab22db0aeaf31"></a>
## `kad_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )
```

operators taking two operands

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_add(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:147](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L147) · [kautodiff.h:148](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)


<a id="method-capi_6fc5b2ad9b567664"></a>
## `kad_avg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_avg ( int n , kad_node_t * * x )
```

operators taking an indefinite number of operands (e.g. pooling)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_avg(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:187](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L187) · [kautodiff.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)


<a id="method-capi_0d27fe4c69897794"></a>
## `kad_avg1d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `kernel_size` | `int` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_avg1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

1D average pooling

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_avg1d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169) · [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)


<a id="method-capi_1f4d7d8662a7a2f8"></a>
## `kad_ce_bin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )
```

binary cross-entropy for (0,1)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_ce_bin(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158) · [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)


<a id="method-capi_d1db985db8c3b958"></a>
## `kad_ce_bin_neg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )
```

binary cross-entropy for (-1,1)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_ce_bin_neg(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159) · [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)


<a id="method-capi_a3b11324a4cc9e7e"></a>
## `kad_ce_multi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )
```

multi-class cross-entropy; x is the preidction and y is the truth

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_ce_multi(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157) · [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)


<a id="method-capi_9d3550c78423a741"></a>
## `kad_ce_multi_weighted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pred` | `kad_node_t *` | Parameter of the source C declaration. |
| `truth` | `kad_node_t *` | Parameter of the source C declaration. |
| `weight` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_ce_multi_weighted ( kad_node_t * pred , kad_node_t * truth , kad_node_t * weight )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_ce_multi_weighted(pred := input_pred; truth := input_truth; weight := input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aae615381212e700"></a>
## `kad_check_grad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `kad_node_t * *` | Parameter of the source C declaration. |
| `from` | `int` | Parameter of the source C declaration. |

```c
void kad_check_grad ( int n , kad_node_t * * a , int from )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_check_grad(n := input_n; a := input_a; from := input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:224](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c6ca95c37cb29f1"></a>
## `kad_clone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * *` | Parameter of the source C declaration. |
| `batch_size` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * * kad_clone ( int n , kad_node_t * * v , int batch_size )
```

**Native result:** `kad_node_t * *`.

**Call shape:**

```lm2
ml\kann\kad_clone(n := input_n; v := input_v; batch_size := input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:140](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95a3f31afcb314b8"></a>
## `kad_cmul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y^T (column-wise matrix product; i.e. y is transposed)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_cmul(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153) · [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)


<a id="method-capi_7e95130378a9b29c"></a>
## `kad_compile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_node` | `int *` | Parameter of the source C declaration. |
| `n_roots` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * * kad_compile ( int * n_node , int n_roots , ... )
```

an alternative API to above

**Native result:** `kad_node_t * *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100) · [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)


<a id="method-capi_edcf4e1e498559b6"></a>
## `kad_compile_array`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_node` | `int *` | number of nodes (out) |
| `n_roots` | `int` | number of nodes without predecessors |
| `roots` | `kad_node_t * *` | list of nodes without predecessors |

```c
kad_node_t * * kad_compile_array ( int * n_node , int n_roots , kad_node_t * * roots )
```

Compile/linearize a computational graph

IMPORTANT: kad_node_t::tmp MUST BE set to zero before calling this function

**Result:** list of nodes, of size *n_node

**Call shape:**

```lm2
ml\kann\kad_compile_array(n_node := input_n_node; n_roots := input_n_roots; roots := input_roots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.c:431](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L431) · [kautodiff.h:89](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L89) · [kautodiff.h:98](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)


<a id="method-capi_e381295b3ef30304"></a>
## `kad_concat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `axis` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kad_concat ( int axis , int n , ... )
```

concatenate on the axis-th dimension

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199) · [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)


<a id="method-capi_4f0228f3ef56b3f1"></a>
## `kad_concat_array`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `axis` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_concat_array ( int axis , int n , kad_node_t * * p )
```

the array version of concat

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_concat_array(axis := input_axis; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200) · [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)


<a id="method-capi_146cd3b48f3751fd"></a>
## `kad_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float *` | Parameter of the source C declaration. |
| `n_d` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kad_const ( float * x , int n_d , ... )
```

a constant; no gradients computed; not unrolled

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144) · [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)


<a id="method-capi_7b3d5a05d701bded"></a>
## `kad_conv1d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `w` | `kad_node_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_conv1d ( kad_node_t * x , kad_node_t * w , int stride , int pad )
```

1D convolution with weight flipped

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_conv1d(x := input_x; w := input_w; stride := input_stride; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167) · [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)


<a id="method-capi_8a9b2a5916660091"></a>
## `kad_conv2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `w` | `kad_node_t *` | Parameter of the source C declaration. |
| `r_stride` | `int` | Parameter of the source C declaration. |
| `c_stride` | `int` | Parameter of the source C declaration. |
| `r_pad` | `int` | Parameter of the source C declaration. |
| `c_pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_conv2d ( kad_node_t * x , kad_node_t * w , int r_stride , int c_stride , int r_pad , int c_pad )
```

2D convolution with weight matrix flipped

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_conv2d(x := input_x; w := input_w; r_stride := input_r_stride; c_stride := input_c_stride; r_pad := input_r_pad; c_pad := input_c_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165) · [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)


<a id="method-capi_7acc2c90845727a8"></a>
## `kad_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
void kad_delete ( int n , kad_node_t * * a )
```

deallocate a compiled/linearized graph

*********************************
Miscellaneous on compiled graphs *
**********************************

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_delete(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.c:496](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L496) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)


<a id="method-capi_183edfa08931b8ec"></a>
## `kad_drand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `void *` | Parameter of the source C declaration. |

```c
double kad_drand ( void * d )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\kann\kad_drand(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:217](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ed8aa4bf8d2484a"></a>
## `kad_drand_normal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `void *` | Parameter of the source C declaration. |

```c
double kad_drand_normal ( void * d )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\kann\kad_drand_normal(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e7c0206ace0253f"></a>
## `kad_dropout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `r` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )
```

dropout at rate r

******* Sampling related *********

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_dropout(x := input_x; r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.c:273](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L273) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)


<a id="method-capi_c064cb719c5aec17"></a>
## `kad_eval_at`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `kad_node_t * *` | list of nodes |
| `from` | `int` | compute the value at this node, 0<=from<n |

```c
const float * kad_eval_at ( int n , kad_node_t * * a , int from )
```

Compute the value at a node

**Result:** a pointer to the value (pointing to kad_node_t::x, so don't call
free() on it!)

**Call shape:**

```lm2
ml\kann\kad_eval_at(n := input_n; a := input_a; from := input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:103](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L103) · [kautodiff.h:113](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)


<a id="method-capi_537e70060657cbbf"></a>
## `kad_eval_marked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
void kad_eval_marked ( int n , kad_node_t * * a )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_eval_marked(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:115](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e09e074b7201c279"></a>
## `kad_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_exp ( kad_node_t * x )
```

f(x) = exp(x)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_exp(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181) · [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)


<a id="method-capi_e4fc1ecd376b769e"></a>
## `kad_feed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_d` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kad_feed ( int n_d , ... )
```

an input/output; no gradients computed; unrolled

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145) · [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)


<a id="method-capi_bf54fd4d9e028445"></a>
## `kad_grad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | number of nodes |
| `a` | `kad_node_t * *` | list of nodes |
| `from` | `int` | the function node; must be a scalar (compute \nabla a[from]) |

```c
void kad_grad ( int n , kad_node_t * * a , int from )
```

Compute gradient

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_grad(n := input_n; a := input_a; from := input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:118](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L118) · [kautodiff.h:125](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)


<a id="method-capi_7ad113e4ebee4519"></a>
## `kad_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const kad_node_t *` | Parameter of the source C declaration. |

```c
static int kad_len ( const kad_node_t * p )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_len(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e57c1dc4f7e1a5d"></a>
## `kad_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `_n_node` | `int *` | Parameter of the source C declaration. |

```c
kad_node_t * * kad_load ( FILE * fp , int * _n_node )
```

**Native result:** `kad_node_t * *`.

**Call shape:**

```lm2
ml\kann\kad_load(fp := input_fp; _n_node := input__n_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72358cb238599186"></a>
## `kad_log`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_log ( kad_node_t * x )
```

f(x) = log(x)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_log(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182) · [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)


<a id="method-capi_16dff0fed62da5a2"></a>
## `kad_matmul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (general matrix product)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_matmul(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152) · [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)


<a id="method-capi_817b4b6b9a439cb7"></a>
## `kad_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_max ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = max{x_1,...,x_n} (max pooling)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_max(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189) · [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)


<a id="method-capi_555b84f912adce3d"></a>
## `kad_max1d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `kernel_size` | `int` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_max1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

1D max pooling

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_max1d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168) · [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)


<a id="method-capi_b7b6ab957e334eed"></a>
## `kad_max2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `kernel_h` | `int` | Parameter of the source C declaration. |
| `kernel_w` | `int` | Parameter of the source C declaration. |
| `r_stride` | `int` | Parameter of the source C declaration. |
| `c_stride` | `int` | Parameter of the source C declaration. |
| `r_pad` | `int` | Parameter of the source C declaration. |
| `c_pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_max2d ( kad_node_t * x , int kernel_h , int kernel_w , int r_stride , int c_stride , int r_pad , int c_pad )
```

2D max pooling

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_max2d(x := input_x; kernel_h := input_kernel_h; kernel_w := input_kernel_w; r_stride := input_r_stride; c_stride := input_c_stride; r_pad := input_r_pad; c_pad := input_c_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166) · [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)


<a id="method-capi_397d0229a9f7e297"></a>
## `kad_mse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )
```

loss functions; output scalar

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_mse(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:155](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L155) · [kautodiff.h:156](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)


<a id="method-capi_ce1f500ab4ff820d"></a>
## `kad_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (generalized element-wise product)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_mul(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150) · [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)


<a id="method-capi_b3accdba75eb3d12"></a>
## `kad_n_pivots`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_v` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
int kad_n_pivots ( int n_v , kad_node_t * * v )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_n_pivots(n_v := input_n_v; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:138](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dccb406a03bf0fe2"></a>
## `kad_print_graph`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
void kad_print_graph ( FILE * fp , int n , kad_node_t * * v )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_print_graph(fp := input_fp; n := input_n; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54617fea29b749fb"></a>
## `kad_rand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `void *` | Parameter of the source C declaration. |

```c
uint64_t kad_rand ( void * d )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
ml\kann\kad_rand(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b47aaf864360e49c"></a>
## `kad_reduce_mean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )
```

tf.reduce_mean(x, axis)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_reduce_mean(x := input_x; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195) · [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)


<a id="method-capi_5fdf576e49f0284d"></a>
## `kad_reduce_sum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )
```

dimension reduction

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_reduce_sum(x := input_x; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:193](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L193) · [kautodiff.h:194](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)


<a id="method-capi_e3ace1753ea180a3"></a>
## `kad_relu`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_relu ( kad_node_t * x )
```

f(x) = max{0,x} (element-wise rectifier, aka ReLU)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_relu(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178) · [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)


<a id="method-capi_4073921fff24b830"></a>
## `kad_reshape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `n_d` | `int` | Parameter of the source C declaration. |
| `d` | `int *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_reshape ( kad_node_t * x , int n_d , int * d )
```

reshape; similar behavior to TensorFlow's reshape()

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_reshape(x := input_x; n_d := input_n_d; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201) · [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)


<a id="method-capi_533806aa41edf27e"></a>
## `kad_reverse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_reverse ( kad_node_t * x , int axis )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_reverse(x := input_x; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:202](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ebca89b3babe0f7"></a>
## `kad_rng`

### Arguments

No arguments.

```c
void * kad_rng ( void )
```

random number generator

**Native result:** `void *`.

**Call shape:**

```lm2
ml\kann\kad_rng()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [kautodiff.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L213) · [kautodiff.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)


<a id="method-capi_b54805fbdc7aaa3a"></a>
## `kad_sample_normal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_sample_normal ( kad_node_t * x )
```

f(x) = x * r, where r is drawn from a standard normal distribution

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_sample_normal(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172) · [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)


<a id="method-capi_8ca04975c53f90b0"></a>
## `kad_save`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `n_node` | `int` | Parameter of the source C declaration. |
| `node` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
int kad_save ( FILE * fp , int n_node , kad_node_t * * node )
```

graph I/O

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_save(fp := input_fp; n_node := input_n_node; node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L209) · [kautodiff.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)


<a id="method-capi_f5acc2ba3448dc12"></a>
## `kad_saxpy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `float` | Parameter of the source C declaration. |
| `x` | `const float *` | Parameter of the source C declaration. |
| `y` | `float *` | Parameter of the source C declaration. |

```c
void kad_saxpy ( int n , float a , const float * x , float * y )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_saxpy(n := input_n; a := input_a; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9edc40f460c113ad"></a>
## `kad_select`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `kad_node_t * *` | Parameter of the source C declaration. |
| `which` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_select ( int n , kad_node_t * * x , int which )
```

f(x_1,...,x_n;i) = x_i (select pooling; -1 for the last)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_select(n := input_n; x := input_x; which := input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191) · [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)


<a id="method-capi_eef0bca8b0e898ae"></a>
## `kad_sigm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_sigm ( kad_node_t * x )
```

f(x) = 1/(1+exp(-x)) (element-wise sigmoid)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_sigm(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176) · [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)


<a id="method-capi_bd040247e2c7073a"></a>
## `kad_sin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_sin ( kad_node_t * x )
```

f(x) = sin(x)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_sin(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183) · [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)


<a id="method-capi_487e691987a71e0b"></a>
## `kad_size_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * const *` | Parameter of the source C declaration. |

```c
int kad_size_const ( int n , kad_node_t * const * v )
```

total size of all constants

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_size_const(n := input_n; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207) · [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)


<a id="method-capi_227a6b14a1d4413d"></a>
## `kad_size_var`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * const *` | Parameter of the source C declaration. |

```c
int kad_size_var ( int n , kad_node_t * const * v )
```

miscellaneous operations on a compiled graph

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_size_var(n := input_n; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:205](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L205) · [kautodiff.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)


<a id="method-capi_dd6ecbf6637bcea5"></a>
## `kad_slice`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `start` | `int` | Parameter of the source C declaration. |
| `end` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kad_slice ( kad_node_t * x , int axis , int start , int end )
```

special operators

******* Miscellaneous *********

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_slice(x := input_x; axis := input_axis; start := input_start; end := input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.c:291](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L291) · [kautodiff.h:197](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L197) · [kautodiff.h:198](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)


<a id="method-capi_fb101f6e5bfe5032"></a>
## `kad_softmax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_softmax ( kad_node_t * x )
```

f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_softmax(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179) · [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)


<a id="method-capi_9124310967e14942"></a>
## `kad_square`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_square ( kad_node_t * x )
```

operators taking one operand

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_square(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:174](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L174) · [kautodiff.h:175](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)


<a id="method-capi_851fa6042ed5b2f6"></a>
## `kad_srand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `void *` | Parameter of the source C declaration. |
| `seed` | `uint64_t` | Parameter of the source C declaration. |

```c
void kad_srand ( void * d , uint64_t seed )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kad_srand(d := input_d; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2bdf71a24b82150"></a>
## `kad_stack`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_stack ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = [x_1,...,x_n] (stack pooling)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_stack(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190) · [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)


<a id="method-capi_6b5aa5f227feafa6"></a>
## `kad_stdnorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_stdnorm ( kad_node_t * x )
```

layer normalization; applied to the last dimension

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_stdnorm(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185) · [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)


<a id="method-capi_1bba56aa1b23597c"></a>
## `kad_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |
| `y` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x - y (generalized element-wise subtraction)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_sub(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149) · [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)


<a id="method-capi_d11d46cdc06bf60e"></a>
## `kad_switch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `kad_node_t * *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_switch ( int n , kad_node_t * * p )
```

manually (as a hyperparameter) choose one input, default to 0

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_switch(n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203) · [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)


<a id="method-capi_bbe56b2d98652970"></a>
## `kad_sync_dim`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `v` | `kad_node_t * *` | Parameter of the source C declaration. |
| `batch_size` | `int` | Parameter of the source C declaration. |

```c
int kad_sync_dim ( int n , kad_node_t * * v , int batch_size )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kad_sync_dim(n := input_n; v := input_v; batch_size := input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:116](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93e5cb805bbdc6a6"></a>
## `kad_tanh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kad_tanh ( kad_node_t * x )
```

f(x) = (1-exp(-2x)) / (1+exp(-2x)) (element-wise tanh)

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kad_tanh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177) · [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)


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

**Call shape:**

```lm2
ml\kann\kad_trap_fe()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [kautodiff.c:2358](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L2358) · [kautodiff.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L221) · [kautodiff.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)


<a id="method-capi_d66a0ee11268cb80"></a>
## `kad_unroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_v` | `int` | number of nodes |
| `v` | `kad_node_t * *` | list of nodes |
| `new_n` | `int *` | number of nodes in the unrolled graph (out) |
| `len` | `int *` | how many times to unroll, one for each pivot |

```c
kad_node_t * * kad_unroll ( int n_v , kad_node_t * * v , int * new_n , int * len )
```

Unroll a recurrent computation graph

**Result:** list of nodes in the unrolled graph

**Call shape:**

```lm2
ml\kann\kad_unroll(n_v := input_n_v; v := input_v; new_n := input_new_n; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kautodiff.h:127](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L127) · [kautodiff.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)


<a id="method-capi_4955583869d30c7f"></a>
## `kad_var`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float *` | Parameter of the source C declaration. |
| `g` | `float *` | Parameter of the source C declaration. |
| `n_d` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kad_var ( float * x , float * g , int n_d , ... )
```

define a variable, a constant or a feed (placeholder in TensorFlow)

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kautodiff.h:142](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L142) · [kautodiff.h:143](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)


<a id="method-capi_08c8ddbefc4d01b5"></a>
## `kann_RMSprop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | number of variables |
| `h0` | `float` | learning rate |
| `h` | `const float *` | per-variable learning rate; NULL if not applicable |
| `decay` | `float` | RMSprop decay; use 0.9 if unsure |
| `g` | `const float *` | gradient, of size n |
| `t` | `float *` | variables to change |
| `r` | `float *` | memory, of size n |

```c
void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )
```

RMSprop update

************************
** @@MIN: minimization ***
*************************

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_RMSprop(n := input_n; h0 := input_h0; h := input_h; decay := input_decay; g := input_g; t := input_t; r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.c:795](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L795) · [kann.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L190) · [kann.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)


<a id="method-capi_b195ba9b508e75b0"></a>
## `kann_apply1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `x` | `float *` | Parameter of the source C declaration. |

```c
const float * kann_apply1 ( kann_t * a , float * x )
```

**Native result:** `const float *`.

**Call shape:**

```lm2
ml\kann\kann_apply1(a := input_a; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:237](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e213f6a3d82e06a9"></a>
## `kann_apply1_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `x` | `float *` | Parameter of the source C declaration. |
| `ext_flag` | `int` | Parameter of the source C declaration. |
| `ext_label` | `int` | Parameter of the source C declaration. |

```c
const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )
```

**Native result:** `const float *`.

**Call shape:**

```lm2
ml\kann\kann_apply1_to(a := input_a; x := input_x; ext_flag := input_ext_flag; ext_label := input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:236](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20ff420784bebd54"></a>
## `kann_class_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ann` | `const kann_t *` | Parameter of the source C declaration. |
| `base` | `int *` | Parameter of the source C declaration. |

```c
int kann_class_error ( const kann_t * ann , int * base )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kann_class_error(ann := input_ann; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8fb2804d47c5dcac"></a>
## `kann_clone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `batch_size` | `int` | Parameter of the source C declaration. |

```c
kann_t * kann_clone ( kann_t * a , int batch_size )
```

**Native result:** `kann_t *`.

**Call shape:**

```lm2
ml\kann\kann_clone(a := input_a; batch_size := input_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:95](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82c432d9de452161"></a>
## `kann_copy_mt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |
| `mbs` | `int` | mini-batch size; use kad_sync_dim(a->n, a->v, -1) for robustness to RNN |
| `i` | `int` | node ID |

```c
void kann_copy_mt ( kann_t * a , int mbs , int i )
```

Copy internal values back to a node

In the multi-threading mode, node values are stored in kann_t::mt but not in
each node. This function copies values back to a specified node.

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_copy_mt(a := input_a; mbs := input_mbs; i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:139](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L139) · [kann.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)


<a id="method-capi_1fe190d17f88d382"></a>
## `kann_cost`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |
| `cost_label` | `int` | required external label |
| `cal_grad` | `int` | whether to compute gradients |

```c
float kann_cost ( kann_t * a , int cost_label , int cal_grad )
```

Compute the cost and optionally gradients

**Result:** cost

**Call shape:**

```lm2
ml\kann\kann_cost(a := input_a; cost_label := input_cost_label; cal_grad := input_cal_grad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:124](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L124) · [kann.h:133](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)


<a id="method-capi_bff9290feda377d8"></a>
## `kann_cost_fnn1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `float * *` | Parameter of the source C declaration. |
| `y` | `float * *` | Parameter of the source C declaration. |

```c
float kann_cost_fnn1 ( kann_t * a , int n , float * * x , float * * y )
```

**Native result:** `float`.

**Call shape:**

```lm2
ml\kann\kann_cost_fnn1(a := input_a; n := input_n; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:235](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95ad82ede1496f22"></a>
## `kann_data_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `kann_data_t *` | Parameter of the source C declaration. |

```c
void kann_data_free ( kann_data_t * d )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_data_free(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann_data.h:16](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_415712e1bf7c85a7"></a>
## `kann_data_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `const char *` | Parameter of the source C declaration. |

```c
kann_data_t * kann_data_read ( const char * fn )
```

**Native result:** `kann_data_t *`.

**Call shape:**

```lm2
ml\kann\kann_data_read(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann_data.h:15](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b2e99f701e84da9"></a>
## `kann_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |

```c
void kann_delete ( kann_t * a )
```

delete a network generated by kann_new() or kann_layer_final()

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_delete(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96) · [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)


<a id="method-capi_60df097b606fae6b"></a>
## `kann_delete_unrolled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |

```c
void kann_delete_unrolled ( kann_t * a )
```

delete a network generated by kann_unroll()

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_delete_unrolled(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97) · [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)


<a id="method-capi_fefcdd6be914f756"></a>
## `kann_eval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `ext_flag` | `uint32_t` | Parameter of the source C declaration. |
| `ext_label` | `int` | Parameter of the source C declaration. |

```c
int kann_eval ( kann_t * a , uint32_t ext_flag , int ext_label )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kann_eval(a := input_a; ext_flag := input_ext_flag; ext_label := input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:135](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56a585a92fab5895"></a>
## `kann_eval_out`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |

```c
int kann_eval_out ( kann_t * a )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kann_eval_out(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:136](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_643c4425eaf59884"></a>
## `kann_feed_bind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |
| `ext_flag` | `uint32_t` | required external flags |
| `ext_label` | `int32_t` | required external label |
| `x` | `float * *` | pointers (size equal to the number of matching feed nodes) |

```c
int kann_feed_bind ( kann_t * a , uint32_t ext_flag , int32_t ext_label , float * * x )
```

Bind float arrays to feed nodes

**Result:** number of matching feed nodes

**Call shape:**

```lm2
ml\kann\kann_feed_bind(a := input_a; ext_flag := input_ext_flag; ext_label := input_ext_label; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:112](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L112) · [kann.h:122](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)


<a id="method-capi_52b5d97be6564da2"></a>
## `kann_feed_dim`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const kann_t *` | network |
| `ext_flag` | `uint32_t` | required external flags |
| `ext_label` | `int32_t` | required external label |

```c
int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Get the size of a feed node, assuming mini-batch size 1

**Result:** size>=0; -1 if not found; -2 if found multiple

**Call shape:**

```lm2
ml\kann\kann_feed_dim(a := input_a; ext_flag := input_ext_flag; ext_label := input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:162](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L162) · [kann.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)


<a id="method-capi_983d53368a84e5ba"></a>
## `kann_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const kann_t *` | network |
| `ext_flag` | `uint32_t` | required external flags; set to 0 to match all flags |
| `ext_label` | `int32_t` | required external label |

```c
int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Find a node

**Result:** >=0 if found; -1 if not found; -2 if found multiple

**Call shape:**

```lm2
ml\kann\kann_find(a := input_a; ext_flag := input_ext_flag; ext_label := input_ext_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:151](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L151) · [kann.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)


<a id="method-capi_bbe4ad8e3bc846f9"></a>
## `kann_grad_clip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `thres` | `float` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `g` | `float *` | Parameter of the source C declaration. |

```c
float kann_grad_clip ( float thres , int n , float * g )
```

**Native result:** `float`.

**Call shape:**

```lm2
ml\kann\kann_grad_clip(thres := input_thres; n := input_n; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:204](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebe1036791aff840"></a>
## `kann_layer_conv1d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n_flt` | `int` | Parameter of the source C declaration. |
| `k_size` | `int` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pad` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_conv1d ( kad_node_t * in , int n_flt , int k_size , int stride , int pad )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_conv1d(in := input_in; n_flt := input_n_flt; k_size := input_k_size; stride := input_stride; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d31f94c2ec246a4"></a>
## `kann_layer_conv2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n_flt` | `int` | Parameter of the source C declaration. |
| `k_rows` | `int` | Parameter of the source C declaration. |
| `k_cols` | `int` | Parameter of the source C declaration. |
| `stride_r` | `int` | Parameter of the source C declaration. |
| `stride_c` | `int` | Parameter of the source C declaration. |
| `pad_r` | `int` | Parameter of the source C declaration. |
| `pad_c` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_conv2d ( kad_node_t * in , int n_flt , int k_rows , int k_cols , int stride_r , int stride_c , int pad_r , int pad_c )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_conv2d(in := input_in; n_flt := input_n_flt; k_rows := input_k_rows; k_cols := input_k_cols; stride_r := input_stride_r; stride_c := input_stride_c; pad_r := input_pad_r; pad_c := input_pad_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b375eb2557b3da84"></a>
## `kann_layer_cost`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `kad_node_t *` | Parameter of the source C declaration. |
| `n_out` | `int` | Parameter of the source C declaration. |
| `cost_type` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_cost ( kad_node_t * t , int n_out , int cost_type )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_cost(t := input_t; n_out := input_n_out; cost_type := input_cost_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5937fef36b75437e"></a>
## `kann_layer_dense`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n1` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_dense ( kad_node_t * in , int n1 )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_dense(in := input_in; n1 := input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:208](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1ef295ef8008cfc"></a>
## `kann_layer_dense2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_p *` | Parameter of the source C declaration. |
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n1` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_dense2 ( int * offset , kad_node_p * par , kad_node_t * in , int n1 )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_dense2(offset := input_offset; par := input_par; in := input_in; n1 := input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:226](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fa3884abd5fdc76"></a>
## `kann_layer_dropout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `kad_node_t *` | Parameter of the source C declaration. |
| `r` | `float` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_dropout ( kad_node_t * t , float r )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_dropout(t := input_t; r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d785943dd9d0e262"></a>
## `kann_layer_dropout2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_p *` | Parameter of the source C declaration. |
| `t` | `kad_node_t *` | Parameter of the source C declaration. |
| `r` | `float` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_dropout2 ( int * offset , kad_node_p * par , kad_node_t * t , float r )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_dropout2(offset := input_offset; par := input_par; t := input_t; r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:227](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ddaf17ea1b0d3ae3"></a>
## `kann_layer_gru`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n1` | `int` | Parameter of the source C declaration. |
| `rnn_flag` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_gru ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_gru(in := input_in; n1 := input_n1; rnn_flag := input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd5a75817eead49e"></a>
## `kann_layer_gru2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_t * *` | Parameter of the source C declaration. |
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `h0` | `kad_node_t *` | Parameter of the source C declaration. |
| `rnn_flag` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_gru2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_gru2(offset := input_offset; par := input_par; in := input_in; h0 := input_h0; rnn_flag := input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:230](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b7ed1a0529eb21b"></a>
## `kann_layer_input`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n1` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_input ( int n1 )
```

common layers

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_input(n1 := input_n1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L206) · [kann.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)


<a id="method-capi_51ca3601f1e5b66a"></a>
## `kann_layer_layernorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_layernorm ( kad_node_t * in )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_layernorm(in := input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2070c4394c638ea"></a>
## `kann_layer_layernorm2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_t * *` | Parameter of the source C declaration. |
| `in` | `kad_node_t *` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_layernorm2 ( int * offset , kad_node_t * * par , kad_node_t * in )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_layernorm2(offset := input_offset; par := input_par; in := input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:228](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84523910109e65c8"></a>
## `kann_layer_lstm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n1` | `int` | Parameter of the source C declaration. |
| `rnn_flag` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_lstm ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_lstm(in := input_in; n1 := input_n1; rnn_flag := input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:212](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9efbc4031a6bc95"></a>
## `kann_layer_rnn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `n1` | `int` | Parameter of the source C declaration. |
| `rnn_flag` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_rnn ( kad_node_t * in , int n1 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_rnn(in := input_in; n1 := input_n1; rnn_flag := input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b39da2d0e0285b7"></a>
## `kann_layer_rnn2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_t * *` | Parameter of the source C declaration. |
| `in` | `kad_node_t *` | Parameter of the source C declaration. |
| `h0` | `kad_node_t *` | Parameter of the source C declaration. |
| `rnn_flag` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_layer_rnn2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_layer_rnn2(offset := input_offset; par := input_par; in := input_in; h0 := input_h0; rnn_flag := input_rnn_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:229](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d66343a2574c3a1"></a>
## `kann_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `const char *` | Parameter of the source C declaration. |

```c
kann_t * kann_load ( const char * fn )
```

**Native result:** `kann_t *`.

**Call shape:**

```lm2
ml\kann\kann_load(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:243](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_faf96c02ae22a93f"></a>
## `kann_load_fp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |

```c
kann_t * kann_load_fp ( FILE * fp )
```

**Native result:** `kann_t *`.

**Call shape:**

```lm2
ml\kann\kann_load_fp(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:242](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1745e1d1b7d64741"></a>
## `kann_mt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ann` | `kann_t *` | network |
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

**Call shape:**

```lm2
ml\kann\kann_mt(ann := input_ann; n_threads := input_n_threads; max_batch_size := input_max_batch_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:99](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L99) · [kann.h:110](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)


<a id="method-capi_bc4f64cd69969f61"></a>
## `kann_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cost` | `kad_node_t *` | cost node (must be a scalar, i.e. cost->n_d==0) |
| `n_rest` | `int` | number of other nodes without predecessors |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kann_t * kann_new ( kad_node_t * cost , int n_rest , ... )
```

Generate a network from a computational graph

A network must have at least one scalar cost node (i.e. whose n_d==0). It
may optionally contain other cost nodes or output nodes not leading to the
primary cost node.

...     other nodes (of type kad_node_t*) without predecessors

**Result:** network on success, or NULL otherwise

**Call form:** variadic arguments require a finite typed specialization

Source: [kann.h:69](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L69) · [kann.h:82](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)


<a id="method-capi_7c10c6d99eb153dc"></a>
## `kann_new_bias`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_new_bias ( int n )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_new_bias(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8698b6649c673b7d"></a>
## `kann_new_leaf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag` | `uint8_t` | Parameter of the source C declaration. |
| `x0_01` | `float` | Parameter of the source C declaration. |
| `n_d` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kann_new_leaf ( uint8_t flag , float x0_01 , int n_d , ... )
```

flag can be KAD_CONST or KAD_VAR

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218) · [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)


<a id="method-capi_bd684aa8ac206336"></a>
## `kann_new_leaf2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `offset` | `int *` | Parameter of the source C declaration. |
| `par` | `kad_node_p *` | Parameter of the source C declaration. |
| `flag` | `uint8_t` | Parameter of the source C declaration. |
| `x0_01` | `float` | Parameter of the source C declaration. |
| `n_d` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kad_node_t * kann_new_leaf2 ( int * offset , kad_node_p * par , uint8_t flag , float x0_01 , int n_d , ... )
```

**Native result:** `kad_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kann.h:225](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d3c75130d9276bc"></a>
## `kann_new_scalar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag` | `uint8_t` | Parameter of the source C declaration. |
| `x` | `float` | Parameter of the source C declaration. |

```c
kad_node_t * kann_new_scalar ( uint8_t flag , float x )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_new_scalar(flag := input_flag; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14cc94c50803edbc"></a>
## `kann_new_weight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_row` | `int` | Parameter of the source C declaration. |
| `n_col` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_new_weight ( int n_row , int n_col )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_new_weight(n_row := input_n_row; n_col := input_n_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:220](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_871b7681e5076004"></a>
## `kann_new_weight_conv1d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_out` | `int` | Parameter of the source C declaration. |
| `n_in` | `int` | Parameter of the source C declaration. |
| `kernel_len` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_new_weight_conv1d ( int n_out , int n_in , int kernel_len )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_new_weight_conv1d(n_out := input_n_out; n_in := input_n_in; kernel_len := input_kernel_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfa57dfb5e831ff7"></a>
## `kann_new_weight_conv2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_out` | `int` | Parameter of the source C declaration. |
| `n_in` | `int` | Parameter of the source C declaration. |
| `k_row` | `int` | Parameter of the source C declaration. |
| `k_col` | `int` | Parameter of the source C declaration. |

```c
kad_node_t * kann_new_weight_conv2d ( int n_out , int n_in , int k_row , int k_col )
```

**Native result:** `kad_node_t *`.

**Call shape:**

```lm2
ml\kann\kann_new_weight_conv2d(n_out := input_n_out; n_in := input_n_in; k_row := input_k_row; k_col := input_k_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a5589fb03d23b7d"></a>
## `kann_rnn_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |

```c
void kann_rnn_end ( kann_t * a )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_rnn_end(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93e9f7f09fae7151"></a>
## `kann_rnn_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |

```c
void kann_rnn_start ( kann_t * a )
```

Get an RNN ready for continuous feeding

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_rnn_start(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:173](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L173) · [kann.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)


<a id="method-capi_a1e473139a105e9e"></a>
## `kann_save`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `const char *` | Parameter of the source C declaration. |
| `ann` | `kann_t *` | Parameter of the source C declaration. |

```c
void kann_save ( const char * fn , kann_t * ann )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_save(fn := input_fn; ann := input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:241](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e91d8b60c0874fc6"></a>
## `kann_save_fp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `ann` | `kann_t *` | Parameter of the source C declaration. |

```c
void kann_save_fp ( FILE * fp , kann_t * ann )
```

model I/O

********************
** @@IO: model I/O ***
*********************

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_save_fp(fp := input_fp; ann := input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.c:473](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L473) · [kann.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L239) · [kann.h:240](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)


<a id="method-capi_3889aab2e4cf754a"></a>
## `kann_shuffle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `s` | `int *` | Parameter of the source C declaration. |

```c
void kann_shuffle ( int n , int * s )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_shuffle(n := input_n; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13efd091c3c24235"></a>
## `kann_switch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |
| `is_train` | `int` | 0 for prediction network and non-zero for training net |

```c
void kann_switch ( kann_t * a , int is_train )
```

Switch between training and prediction networks (effective only when there are switch nodes)

**Native result:** `void`.

**Call shape:**

```lm2
ml\kann\kann_switch(a := input_a; is_train := input_is_train)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L182) · [kann.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)


<a id="method-capi_a12f82b2fd77319c"></a>
## `kann_train_fnn1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ann` | `kann_t *` | Parameter of the source C declaration. |
| `lr` | `float` | Parameter of the source C declaration. |
| `mini_size` | `int` | Parameter of the source C declaration. |
| `max_epoch` | `int` | Parameter of the source C declaration. |
| `max_drop_streak` | `int` | Parameter of the source C declaration. |
| `frac_val` | `float` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `_x` | `float * *` | Parameter of the source C declaration. |
| `_y` | `float * *` | Parameter of the source C declaration. |

```c
int kann_train_fnn1 ( kann_t * ann , float lr , int mini_size , int max_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kann_train_fnn1(ann := input_ann; lr := input_lr; mini_size := input_mini_size; max_epoch := input_max_epoch; max_drop_streak := input_max_drop_streak; frac_val := input_frac_val; n := input_n; _x := input__x; _y := input__y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:234](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_768441b83edb91f6"></a>
## `kann_train_fnn1b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ann` | `kann_t *` | Parameter of the source C declaration. |
| `lr` | `float` | Parameter of the source C declaration. |
| `mini_size` | `int` | Parameter of the source C declaration. |
| `max_epoch` | `int` | Parameter of the source C declaration. |
| `min_epoch` | `int` | Parameter of the source C declaration. |
| `max_drop_streak` | `int` | Parameter of the source C declaration. |
| `frac_val` | `float` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `_x` | `float * *` | Parameter of the source C declaration. |
| `_y` | `float * *` | Parameter of the source C declaration. |

```c
int kann_train_fnn1b ( kann_t * ann , float lr , int mini_size , int max_epoch , int min_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

operations on network with a single input node and a single output node

*************************************************************
** @@XY: simpler API for network with a single input/output ***
**************************************************************

**Native result:** `int`.

**Call shape:**

```lm2
ml\kann\kann_train_fnn1b(ann := input_ann; lr := input_lr; mini_size := input_mini_size; max_epoch := input_max_epoch; min_epoch := input_min_epoch; max_drop_streak := input_max_drop_streak; frac_val := input_frac_val; n := input_n; _x := input__x; _y := input__y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.c:850](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L850) · [kann.h:232](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L232) · [kann.h:233](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)


<a id="method-capi_2d2a5a75d2d58227"></a>
## `kann_unroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | network |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
kann_t * kann_unroll ( kann_t * a , ... )
```

Unroll an RNN

**Result:** an unrolled network, or NULL if the network is not an RNN

**Call form:** variadic arguments require a finite typed specialization

Source: [kann.h:84](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L84) · [kann.h:92](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)


<a id="method-capi_80de6ae90386b4fc"></a>
## `kann_unroll_array`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `kann_t *` | Parameter of the source C declaration. |
| `len` | `int *` | Parameter of the source C declaration. |

```c
kann_t * kann_unroll_array ( kann_t * a , int * len )
```

**Native result:** `kann_t *`.

**Call shape:**

```lm2
ml\kann\kann_unroll_array(a := input_a; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kann.h:94](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
