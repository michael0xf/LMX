# tensors:utensil — method reference

Pinned source version: `pinned upstream snapshot 2026-07-13`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `ut_mse`

The prediction tensor holds 1 and 3 and the target holds 1 and 1. Request the mean squared error, passing a null gradient pointer.

```lm2
MeanSquareLoss:
    prediction :@tensor.utensil\ut_tensor
    target :@tensor.utensil\ut_tensor
    gradient :@tensor.utensil\ut_tensor
    return: float
    run:
        return: tensor.utensil\ut_mse(prediction target gradient)
```

The squared differences are 0 and 4. Their mean is 2.

[`ut_mse`](#method-capi_39f1c95ba963d9cb)

## Practical examples

- [An Utensil matrix product](#scenario-more_science_utensil_matrix_product)

## Function examples

[`ut_clone`](#worked-capi_8dbff3b9f9b59fd7) · [`ut_global_avgpool2d`](#worked-capi_5c1951294be48454) · [`ut_layernorm_alloc`](#worked-capi_8149f5151d020171) · [`ut_linear_forward`](#worked-capi_8f9847aea7bbb0c2)

[`ut_lstm_free`](#worked-capi_92ec5eff87bb8ad3) · [`ut_randn`](#worked-capi_b6beaacb0d6c64bb) · [`ut_sgd_free`](#worked-capi_3272f0466d3f1099)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e871f22b6286960e"></a>
## `ew_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `b` | `const: @float` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_add ( float * out , const float * a , const float * b , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_add`](../tensor.lm2#L1236):**

```lm2
tensor.utensil\ew_add(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

Source: [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_085c65e734954d94"></a>
## `ew_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `kern` | `const: @char` | Metal compute-kernel name used for the GPU elementwise implementation. † |
| `fn` | `ew_binary_fn_callback` | CPU fallback function receiving output, input array(s), and element count. † |

**LMX result type:** `@ut_tensor`.

```c
static ut_tensor * ew_binary ( ut_tensor * a , ut_tensor * b , const char * kern , void ( * fn ) ( float * , const float * , const float * , int ) )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ew_binary`](../tensor.lm2#L2061):**

```lm2
tensor.utensil\ew_binary(input_a input_b input_kern input_fn)
```

**Implementation in header:** [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2046)

Source: [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2046)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_4fd522c4c1c363b1"></a>
## `ew_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `b` | `const: @float` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_div ( float * out , const float * a , const float * b , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_div`](../tensor.lm2#L1248):**

```lm2
tensor.utensil\ew_div(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

Source: [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_6dd67b0735212499"></a>
## `ew_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_exp ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_exp`](../tensor.lm2#L1289):**

```lm2
tensor.utensil\ew_exp(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_865df414a4cd29bf"></a>
## `ew_hardsigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_hardsigmoid ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_hardsigmoid`](../tensor.lm2#L1300):**

```lm2
tensor.utensil\ew_hardsigmoid(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_2d6ff3fb9a1a2678"></a>
## `ew_hardswish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_hardswish ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_hardswish`](../tensor.lm2#L1311):**

```lm2
tensor.utensil\ew_hardswish(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_02ce32afc8026286"></a>
## `ew_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `b` | `const: @float` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_mul ( float * out , const float * a , const float * b , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_mul`](../tensor.lm2#L1260):**

```lm2
tensor.utensil\ew_mul(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

Source: [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_267b0ee571ca14e8"></a>
## `ew_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_neg ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_neg`](../tensor.lm2#L1322):**

```lm2
tensor.utensil\ew_neg(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_cc68fae88512fecc"></a>
## `ew_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_relu ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_relu`](../tensor.lm2#L1333):**

```lm2
tensor.utensil\ew_relu(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_0ad7f5b083f9a609"></a>
## `ew_relu6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_relu6 ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_relu6`](../tensor.lm2#L1344):**

```lm2
tensor.utensil\ew_relu6(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_0c60b894c8c18922"></a>
## `ew_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_sigmoid ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_sigmoid`](../tensor.lm2#L1355):**

```lm2
tensor.utensil\ew_sigmoid(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_6f1f2850407cd481"></a>
## `ew_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `b` | `const: @float` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_sub ( float * out , const float * a , const float * b , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_sub`](../tensor.lm2#L1272):**

```lm2
tensor.utensil\ew_sub(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

Source: [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1223)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_c105a1a0a4fdc4f8"></a>
## `ew_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const: @float` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_tanh ( float * out , const float * a , int n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_tanh`](../tensor.lm2#L1366):**

```lm2
tensor.utensil\ew_tanh(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

Source: [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1277)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_2b46ff4a774d494d"></a>
## `ew_unary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `kern` | `const: @char` | Metal compute-kernel name used for the GPU elementwise implementation. † |
| `fn` | `ew_unary_fn_callback` | CPU fallback function receiving output, input array(s), and element count. † |

**LMX result type:** `@ut_tensor`.

```c
static ut_tensor * ew_unary ( ut_tensor * a , const char * kern , void ( * fn ) ( float * , const float * , int ) )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ew_unary`](../tensor.lm2#L1824):**

```lm2
tensor.utensil\ew_unary(input_a input_kern input_fn)
```

**Implementation in header:** [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1810)

Source: [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1810)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_0b91f3608b77d01b"></a>
## `gemm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @float` | Left matrix operand of C = op(A) × op(B). † |
| `b` | `const: @float` | Right matrix operand of C = op(A) × op(B). † |
| `c` | `@float` | Destination matrix for the product. † |
| `m` | `int` | Number of rows of the output matrix. † |
| `n` | `int` | Number of columns of the output matrix. † |
| `k` | `int` | Shared inner dimension of the matrix product. † |
| `ta` | `native_bool` | Treat the left matrix operand as transposed. † |
| `tb` | `native_bool` | Treat the right matrix operand as transposed. † |

```c
static void gemm ( const float * a , const float * b , float * c , int m , int n , int k , bool ta , bool tb )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`gemm`](../tensor.lm2#L1006):**

```lm2
tensor.utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
```

**Implementation in header:** [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-988)

Source: [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-988)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e73600adbdf136ec"></a>
## `ut_adam_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `n` | `int` | Number of parameter tensors attached to the optimizer. † |
| `lr` | `float` | Step size multiplying the optimizer's parameter updates. † |
| `beta1` | `float` | Exponential averaging coefficient for the gradient first moment. † |
| `beta2` | `float` | Exponential averaging coefficient for the squared-gradient second moment. † |
| `eps` | `float` | Stabilizing value added in the adaptive update denominator. † |
| `wd` | `float` | Decoupled weight-decay coefficient used by the AdamW update. † |

**LMX result type:** `ut_adam`.

```c
ut_adam ut_adam_alloc ( ut_tensor * * params , int n , float lr , float beta1 , float beta2 , float eps , float wd )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_adam`.

**Call shape [`ut_adam_alloc`](../tensor.lm2#L1407):**

```lm2
tensor.utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
```

**Implementation in header:** [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1390)

Source: [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1390)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_aa9ef598a469c5a3"></a>
## `ut_adam_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_adam` | Adam optimizer with parameters, gradient accumulators, first/second moments, learning settings, and step count. † |

```c
void ut_adam_free ( ut_adam * o )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_adam_free`](../tensor.lm2#L2133):**

```lm2
tensor.utensil\ut_adam_free(input_o)
```

**Implementation in header:** [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2124)

Source: [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2124)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9e39a0f2c0dd62a4"></a>
## `ut_adam_step`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_adam` | Adam optimizer with parameters, gradient accumulators, first/second moments, learning settings, and step count. † |
| `clip` | `float` | Absolute per-element gradient limit applied before the parameter update. † |

```c
void ut_adam_step ( ut_adam * o , float clip )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_adam_step`](../tensor.lm2#L1423):**

```lm2
tensor.utensil\ut_adam_step(input_o input_clip)
```

**Implementation in header:** [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1412)

Source: [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1412)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_52be36968b5e4ae4"></a>
## `ut_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_add ( ut_tensor * a , ut_tensor * b )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_add`](../tensor.lm2#L2451):**

```lm2
tensor.utensil\ut_add(input_a input_b)
```

**Implementation in header:** [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

Source: [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_59c8723362d40f5e"></a>
## `ut_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const: @int` | Array of tensor dimension lengths. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_alloc ( int ndim , const int * dim , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_alloc`](../tensor.lm2#L1060):**

```lm2
tensor.utensil\ut_alloc(input_ndim input_dim input_dev)
```

**Implementation in header:** [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1047)

Source: [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1047)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_34f7cef6fb928adb"></a>
## `ut_avgpool2d`

(padding counts as zero, matching PyTorch's count_include_pad=True default)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], mean over each kh x kw window per channel |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_avgpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_avgpool2d`](../tensor.lm2#L1961):**

```lm2
tensor.utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1946)

Source: [utensil.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2689) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1946) · [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1946)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_4da17210055bc61b"></a>
## `ut_avgpool2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `N` | `int` | Batch item count. † |
| `C` | `int` | Number of input channels. † |
| `H` | `int` | Input image height in spatial elements. † |
| `W` | `int` | Input image width in spatial elements. † |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_avgpool2d_backward ( ut_tensor * grad_out , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_avgpool2d_backward`](../tensor.lm2#L2019):**

```lm2
tensor.utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2001)

Source: [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2001)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9455cd4b18870b14"></a>
## `ut_batchnorm2d_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Number of channels processed independently by the layer. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_batchnorm2d`.

```c
ut_batchnorm2d ut_batchnorm2d_alloc ( int c , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_batchnorm2d`.

**Call shape [`ut_batchnorm2d_alloc`](../tensor.lm2#L1203):**

```lm2
tensor.utensil\ut_batchnorm2d_alloc(input_c input_dev)
```

**Implementation in header:** [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1192)

Source: [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1192)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_95f7ded0bddf847a"></a>
## `ut_batchnorm2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Channel normalization parameters with gain, bias, running mean/variance, epsilon, and momentum. † |
| `cache` | `@ut_batchnorm2d_cache` | Normalized channel values and reciprocal standard deviations retained for backpropagation. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_batchnorm2d_backward ( ut_batchnorm2d * l , ut_batchnorm2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_batchnorm2d_backward`](../tensor.lm2#L1445):**

```lm2
tensor.utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1428)

Source: [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1428) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1428) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1428)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9e0f2c10238c9127"></a>
## `ut_batchnorm2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_batchnorm2d_cache` | Normalized channel values and reciprocal standard deviations retained for backpropagation. † |

```c
void ut_batchnorm2d_cache_free ( ut_batchnorm2d_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_batchnorm2d_cache_free`](../tensor.lm2#L2161):**

```lm2
tensor.utensil\ut_batchnorm2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2152)

Source: [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2152) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2152)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_1b32303707fde3df"></a>
## `ut_batchnorm2d_forward`

stats and updates running_mean/running_var (EMA); training=false normalises with the running stats instead (eval/inference), matching nn.BatchNorm2d.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Channel normalization parameters with gain, bias, running mean/variance, epsilon, and momentum. † |
| `x` | `@ut_tensor` | [N,C,H,W] — normalises each channel over N,H,W. training=true uses batch |
| `training` | `native_bool` | Use current batch statistics and update running statistics when true; otherwise use stored running statistics. † |
| `cache` | `@ut_batchnorm2d_cache` | Normalized channel values and reciprocal standard deviations retained for backpropagation. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_batchnorm2d_forward ( ut_batchnorm2d * l , ut_tensor * x , bool training , ut_batchnorm2d_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_batchnorm2d_forward`](../tensor.lm2#L1470):**

```lm2
tensor.utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
```

**Implementation in header:** [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1450)

Source: [utensil.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2389) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1450) · [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1450) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1450) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1450)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_92d0513e387a6138"></a>
## `ut_batchnorm2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Channel normalization parameters with gain, bias, running mean/variance, epsilon, and momentum. † |

```c
void ut_batchnorm2d_free ( ut_batchnorm2d * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_batchnorm2d_free`](../tensor.lm2#L2147):**

```lm2
tensor.utensil\ut_batchnorm2d_free(input_l)
```

**Implementation in header:** [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2138)

Source: [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2138) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2138)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_8dbff3b9f9b59fd7"></a>
## `ut_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_clone ( ut_tensor * t )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_clone`](../tensor.lm2#L2543):**

```lm2
tensor.utensil\ut_clone(input_t)
```

<a id="worked-capi_8dbff3b9f9b59fd7"></a>
**LMX example · `ut_clone`**

Save the address returned by `ut_clone` and check it before accessing the data.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_clone(t)
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2534)

Source: [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2534)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_ee8ebacd9ad53d8f"></a>
## `ut_col2im`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `N` | `int` | Batch item count. † |
| `C` | `int` | Number of input channels. † |
| `H` | `int` | Input image height in spatial elements. † |
| `W` | `int` | Input image width in spatial elements. † |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_col2im ( ut_tensor * col , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_col2im`](../tensor.lm2#L1997):**

```lm2
tensor.utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:1979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1979)

Source: [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:1979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1979)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_557e3be547b1ed3f"></a>
## `ut_conv1d_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in_c` | `int` | Number of channels accepted by the convolution. † |
| `out_c` | `int` | Number of learned filters and output channels. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |
| `bias` | `native_bool` | Whether to allocate an additive bias parameter. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_conv1d`.

```c
ut_conv1d ut_conv1d_alloc ( int in_c , int out_c , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_conv1d`.

**Call shape [`ut_conv1d_alloc`](../tensor.lm2#L1126):**

```lm2
tensor.utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

Source: [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_8b44ac173c4d995f"></a>
## `ut_conv1d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv1d` | One-dimensional convolution layer with kernel weights, bias, channel counts, stride, and padding. † |
| `cache` | `@ut_conv1d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_conv1d_backward ( ut_conv1d * l , ut_conv1d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv1d_backward`](../tensor.lm2#L1491):**

```lm2
tensor.utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1475)

Source: [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1475) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1475) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1475)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_0d8abb8b15a44573"></a>
## `ut_conv1d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_conv1d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

```c
void ut_conv1d_cache_free ( ut_conv1d_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv1d_cache_free`](../tensor.lm2#L2188):**

```lm2
tensor.utensil\ut_conv1d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2180)

Source: [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2180) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2180)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_3eddd40cbd8da0e2"></a>
## `ut_conv1d_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv1d` | One-dimensional convolution layer with kernel weights, bias, channel counts, stride, and padding. † |
| `x` | `@ut_tensor` | [N, C, L] — treat as [N, C, 1, L] for conv2d im2col |
| `cache` | `@ut_conv1d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_conv1d_forward ( ut_conv1d * l , ut_tensor * x , ut_conv1d_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv1d_forward`](../tensor.lm2#L1510):**

```lm2
tensor.utensil\ut_conv1d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1496)

Source: [utensil.h:1684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1684) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1496) · [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1496) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1496) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1496)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_47ec9aefa7976e52"></a>
## `ut_conv1d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv1d` | One-dimensional convolution layer with kernel weights, bias, channel counts, stride, and padding. † |

```c
void ut_conv1d_free ( ut_conv1d * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv1d_free`](../tensor.lm2#L2175):**

```lm2
tensor.utensil\ut_conv1d_free(input_l)
```

**Implementation in header:** [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2166)

Source: [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2166) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2166)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_fe64cd1b5f868859"></a>
## `ut_conv2d_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in_c` | `int` | Number of channels accepted by the convolution. † |
| `out_c` | `int` | Number of learned filters and output channels. † |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |
| `bias` | `native_bool` | Whether to allocate an additive bias parameter. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_conv2d`.

```c
ut_conv2d ut_conv2d_alloc ( int in_c , int out_c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_conv2d`.

**Call shape [`ut_conv2d_alloc`](../tensor.lm2#L1083):**

```lm2
tensor.utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1065)

Source: [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1065)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_502e0fcc8455fd43"></a>
## `ut_conv2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv2d` | Two-dimensional convolution layer with kernel weights, bias, spatial sizes, stride, and padding. † |
| `cache` | `@ut_conv2d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_conv2d_backward ( ut_conv2d * l , ut_conv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv2d_backward`](../tensor.lm2#L1531):**

```lm2
tensor.utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1515)

Source: [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1515) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1515) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1515)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_420418002bd240ae"></a>
## `ut_conv2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_conv2d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

```c
void ut_conv2d_cache_free ( ut_conv2d_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv2d_cache_free`](../tensor.lm2#L2215):**

```lm2
tensor.utensil\ut_conv2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2207)

Source: [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2207) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2207)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_b77568783e1ab562"></a>
## `ut_conv2d_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv2d` | Two-dimensional convolution layer with kernel weights, bias, spatial sizes, stride, and padding. † |
| `x` | `@ut_tensor` | [N, in_c, H, W] |
| `cache` | `@ut_conv2d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_conv2d_forward ( ut_conv2d * l , ut_tensor * x , ut_conv2d_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv2d_forward`](../tensor.lm2#L1550):**

```lm2
tensor.utensil\ut_conv2d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1536)

Source: [utensil.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2032) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1536) · [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1536) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1536) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1536)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_7ec4c9b337a87d2c"></a>
## `ut_conv2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv2d` | Two-dimensional convolution layer with kernel weights, bias, spatial sizes, stride, and padding. † |

```c
void ut_conv2d_free ( ut_conv2d * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv2d_free`](../tensor.lm2#L2202):**

```lm2
tensor.utensil\ut_conv2d_free(input_l)
```

**Implementation in header:** [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2193)

Source: [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2193) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2193)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_856e80e7a2f7330e"></a>
## `ut_cross_entropy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `logits` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `labels` | `const: @int` | Integer target-class index for each item in the batch. † |
| `grad_in` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `float`.

```c
float ut_cross_entropy ( ut_tensor * logits , const int * labels , ut_tensor * grad_in )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `float`.

**Call shape [`ut_cross_entropy`](../tensor.lm2#L1842):**

```lm2
tensor.utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
```

**Implementation in header:** [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1829)

Source: [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1829)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_45efe6caa18951e8"></a>
## `ut_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_div ( ut_tensor * a , ut_tensor * b )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_div`](../tensor.lm2#L2461):**

```lm2
tensor.utensil\ut_div(input_a input_b)
```

**Implementation in header:** [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

Source: [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_118ec78122f0629f"></a>
## `ut_dwconv2d_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Number of channels processed independently by the layer. † |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |
| `bias` | `native_bool` | Whether to allocate an additive bias parameter. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_dwconv2d`.

```c
ut_dwconv2d ut_dwconv2d_alloc ( int c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_dwconv2d`.

**Call shape [`ut_dwconv2d_alloc`](../tensor.lm2#L1105):**

```lm2
tensor.utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1088)

Source: [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1088)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_4d4dbabf530717a9"></a>
## `ut_dwconv2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_dwconv2d` | Depthwise convolution layer with a separate spatial filter and bias per channel. † |
| `cache` | `@ut_dwconv2d_cache` | Retained forward input used for depthwise-convolution gradients. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_dwconv2d_backward ( ut_dwconv2d * l , ut_dwconv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_dwconv2d_backward`](../tensor.lm2#L1570):**

```lm2
tensor.utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1555)

Source: [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1555) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1555) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1555)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_cfc95059a5a34f0b"></a>
## `ut_dwconv2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_dwconv2d_cache` | Retained forward input used for depthwise-convolution gradients. † |

```c
void ut_dwconv2d_cache_free ( ut_dwconv2d_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_dwconv2d_cache_free`](../tensor.lm2#L2241):**

```lm2
tensor.utensil\ut_dwconv2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2233)

Source: [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2233) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2233)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_fcf75e38df77fecc"></a>
## `ut_dwconv2d_forward`

filter (no cross-channel mixing) -- the depthwise half of a depthwise- separable conv; follow with a 1x1 ut_conv2d for the pointwise half.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_dwconv2d` | Depthwise convolution layer with a separate spatial filter and bias per channel. † |
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], each channel convolved with its own kh x kw |
| `cache` | `@ut_dwconv2d_cache` | Retained forward input used for depthwise-convolution gradients. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_dwconv2d_forward ( ut_dwconv2d * l , ut_tensor * x , ut_dwconv2d_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_dwconv2d_forward`](../tensor.lm2#L1590):**

```lm2
tensor.utensil\ut_dwconv2d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1575)

Source: [utensil.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2221) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1575) · [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1575) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1575) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1575)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e9fd67eabb07f27e"></a>
## `ut_dwconv2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_dwconv2d` | Depthwise convolution layer with a separate spatial filter and bias per channel. † |

```c
void ut_dwconv2d_free ( ut_dwconv2d * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_dwconv2d_free`](../tensor.lm2#L2228):**

```lm2
tensor.utensil\ut_dwconv2d_free(input_l)
```

**Implementation in header:** [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2220)

Source: [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2220) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2220)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_f00218bf6cf6b71e"></a>
## `ut_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_exp ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_exp`](../tensor.lm2#L2374):**

```lm2
tensor.utensil\ut_exp(input_a)
```

**Implementation in header:** [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_14e57780f153cdb9"></a>
## `ut_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_free ( ut_tensor * t )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_free`](../tensor.lm2#L2564):**

```lm2
tensor.utensil\ut_free(input_t)
```

**Implementation in header:** [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

Source: [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9c43ada477b4cb96"></a>
## `ut_from_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const: @int` | Array of tensor dimension lengths. † |
| `data` | `const: @float` | Float values copied into the newly created tensor. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_from_data ( int ndim , const int * dim , const float * data , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_from_data`](../tensor.lm2#L1042):**

```lm2
tensor.utensil\ut_from_data(input_ndim input_dim input_data input_dev)
```

**Implementation in header:** [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1027)

Source: [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1027)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_5c1951294be48454"></a>
## `ut_global_avgpool2d`

========================================================= Pooling =========================================================

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C], averaging each channel over H,W. No cache: backward |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_global_avgpool2d ( ut_tensor * x )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_global_avgpool2d`](../tensor.lm2#L2597):**

```lm2
tensor.utensil\ut_global_avgpool2d(input_x)
```

<a id="worked-capi_5c1951294be48454"></a>
**LMX example · `ut_global_avgpool2d`**

Save the address returned by `ut_global_avgpool2d` and check it before accessing the data.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_global_avgpool2d(x)
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

only needs H,W, which the caller already has from x's own shape.

</details>

**Implementation in header:** [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2586)

Source: [utensil.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2582) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2586) · [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2586)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9c242de238dfd36b"></a>
## `ut_global_avgpool2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `H` | `int` | Input image height in spatial elements. † |
| `W` | `int` | Input image width in spatial elements. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_global_avgpool2d_backward ( ut_tensor * grad_out , int H , int W )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_global_avgpool2d_backward`](../tensor.lm2#L1925):**

```lm2
tensor.utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
```

**Implementation in header:** [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:1913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1913)

Source: [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:1913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1913)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_ba790c753ff5b3f2"></a>
## `ut_hardsigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_hardsigmoid ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_hardsigmoid`](../tensor.lm2#L2383):**

```lm2
tensor.utensil\ut_hardsigmoid(input_a)
```

**Implementation in header:** [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e65bfe2bdcff6716"></a>
## `ut_hardswish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_hardswish ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_hardswish`](../tensor.lm2#L2392):**

```lm2
tensor.utensil\ut_hardswish(input_a)
```

**Implementation in header:** [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_671ce4019116b561"></a>
## `ut_im2col`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_im2col ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_im2col`](../tensor.lm2#L1974):**

```lm2
tensor.utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1946)

Source: [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1946)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_14388960473b2af6"></a>
## `ut_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `ut_shape` | Shape and strides used to convert multidimensional coordinates to a flat index. † |
| `idx` | `const: @int` | Coordinate index for each tensor dimension. † |

**LMX result type:** `int`.

```c
int ut_index ( ut_shape s , const int * idx )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `int`.

**Call shape [`ut_index`](../tensor.lm2#L2110):**

```lm2
tensor.utensil\ut_index(input_s input_idx)
```

**Implementation in header:** [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2099)

Source: [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2099)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_8149f5151d020171"></a>
## `ut_layernorm_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | Length of the last dimension normalized independently in each row. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_layernorm`.

```c
ut_layernorm ut_layernorm_alloc ( int d , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_layernorm`.

**Call shape [`ut_layernorm_alloc`](../tensor.lm2#L1218):**

```lm2
tensor.utensil\ut_layernorm_alloc(input_d input_dev)
```

<a id="worked-capi_8149f5151d020171"></a>
**LMX example · `ut_layernorm_alloc`**

Collect the inputs of `ut_layernorm_alloc` in one method description.

```lm2
ReadUtLayernormAlloc:
    d :int
    dev :tensor.utensil\ut_dev
    return: tensor.utensil\ut_layernorm
    run:
        return: tensor.utensil\ut_layernorm_alloc(d dev)
```

Calling `run` yields a `ut_layernorm` value that another method of the same input type can receive.

**Implementation in header:** [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1207)

Source: [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1207)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_2c490674af9c2e3a"></a>
## `ut_layernorm_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_layernorm` | Layer normalization parameters: gain, bias, normalized dimension length, and stabilizing epsilon. † |
| `cache` | `@ut_layernorm_cache` | Normalized values, means, and reciprocal standard deviations retained for backpropagation. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_layernorm_backward ( ut_layernorm * l , ut_layernorm_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_layernorm_backward`](../tensor.lm2#L1612):**

```lm2
tensor.utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1595)

Source: [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1595) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1595) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1595)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_458ae397d6beaa55"></a>
## `ut_layernorm_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_layernorm_cache` | Normalized values, means, and reciprocal standard deviations retained for backpropagation. † |

```c
void ut_layernorm_cache_free ( ut_layernorm_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_layernorm_cache_free`](../tensor.lm2#L2269):**

```lm2
tensor.utensil\ut_layernorm_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2260)

Source: [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2260) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2260)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_2fb3e217e8d528e9"></a>
## `ut_layernorm_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_layernorm` | Layer normalization parameters: gain, bias, normalized dimension length, and stabilizing epsilon. † |
| `x` | `@ut_tensor` | [..., d]  — normalises the last dimension |
| `cache` | `@ut_layernorm_cache` | Normalized values, means, and reciprocal standard deviations retained for backpropagation. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_layernorm_forward ( ut_layernorm * l , ut_tensor * x , ut_layernorm_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_layernorm_forward`](../tensor.lm2#L1632):**

```lm2
tensor.utensil\ut_layernorm_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1617)

Source: [utensil.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1445) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1617) · [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1617) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1617) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1617)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_57c2ad3a41a5a528"></a>
## `ut_layernorm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_layernorm` | Layer normalization parameters: gain, bias, normalized dimension length, and stabilizing epsilon. † |

```c
void ut_layernorm_free ( ut_layernorm * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_layernorm_free`](../tensor.lm2#L2255):**

```lm2
tensor.utensil\ut_layernorm_free(input_l)
```

**Implementation in header:** [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2246)

Source: [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2246) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2246)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_c3b73b76ae911add"></a>
## `ut_linear_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `int` | Number of input features per item or time step. † |
| `out` | `int` | Number of output features of the affine layer. † |
| `bias` | `native_bool` | Whether to allocate an additive bias parameter. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_linear`.

```c
ut_linear ut_linear_alloc ( int in , int out , bool bias , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_linear`.

**Call shape [`ut_linear_alloc`](../tensor.lm2#L1145):**

```lm2
tensor.utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
```

**Implementation in header:** [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1131)

Source: [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1131)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_6eb76c8d41b7d9f8"></a>
## `ut_linear_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_linear` | Affine layer containing input/output dimensions, weights, and optional bias. † |
| `x` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_linear_backward ( ut_linear * l , ut_tensor * x , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_linear_backward`](../tensor.lm2#L1668):**

```lm2
tensor.utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1654)

Source: [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1654) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1654)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_8f9847aea7bbb0c2"></a>
## `ut_linear_forward`

out = x @ W + bias

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_linear` | Affine layer containing input/output dimensions, weights, and optional bias. † |
| `x` | `@ut_tensor` | [B,in], W:[in,out] → out:[B,out] |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_linear_forward ( ut_linear * l , ut_tensor * x )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_linear_forward`](../tensor.lm2#L1649):**

```lm2
tensor.utensil\ut_linear_forward(input_l input_x)
```

<a id="worked-capi_8f9847aea7bbb0c2"></a>
**LMX example · `ut_linear_forward`**

Save the address returned by `ut_linear_forward` and check it before accessing the data.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_linear_forward(l x)
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1637)

Source: [utensil.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1337) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1637) · [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1637) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1637)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_11f1a742d3eaf85c"></a>
## `ut_linear_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_linear` | Affine layer containing input/output dimensions, weights, and optional bias. † |

```c
void ut_linear_free ( ut_linear * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_linear_free`](../tensor.lm2#L2282):**

```lm2
tensor.utensil\ut_linear_free(input_l)
```

**Implementation in header:** [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2274)

Source: [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2274) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2274)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_59216c3c357f44e1"></a>
## `ut_lstm_alloc`

========================================================= LSTM ========================================================= Vanilla single-layer LSTM. The two big matmuls per step (x@W_ih, h@W_hh) go through ut_matmul, so they run on whichever device the weights/inputs are on; the gating nonlinearities and state update are a plain CPU loop, the same way conv1d/conv2d finish their bias-add and layernorm/batchnorm2d compute their statistics. Stacking layers or running bidirectionally is left to the caller — wire two ut_lstm instances together.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `int` | Number of input features per item or time step. † |
| `hidden` | `int` | Number of hidden and cell-state components in each LSTM step. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `ut_lstm`.

```c
ut_lstm ut_lstm_alloc ( int in , int hidden , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_lstm`.

**Call shape [`ut_lstm_alloc`](../tensor.lm2#L1166):**

```lm2
tensor.utensil\ut_lstm_alloc(input_in input_hidden input_dev)
```

**Implementation in header:** [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1150)

Source: [utensil.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1777) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1150) · [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1150)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_86807652916e09e0"></a>
## `ut_lstm_backward`

zeroed [B,hidden] tensor at the last step of a sequence). Accumulates into dW_ih/dW_hh/db (caller-owned accumulators, like every other _backward in this file); writes fresh *dx/*dh_prev/*dc_prev.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |
| `c` | `@ut_lstm_cache` | Per-step saved input, prior hidden/cell states, gate activations, and new cell state. † |
| `dh` | `@ut_tensor` | gradient w.r.t. this step's h (recurrent + any direct consumer). |
| `dc` | `@ut_tensor` | gradient w.r.t. this step's c flowing in from the next step (pass a |
| `dW_ih` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW_hh` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dx` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dh_prev` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dc_prev` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_lstm_backward ( ut_lstm * l , ut_lstm_cache * c , ut_tensor * dh , ut_tensor * dc , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db , ut_tensor * * dx , ut_tensor * * dh_prev , ut_tensor * * dc_prev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_backward`](../tensor.lm2#L1696):**

```lm2
tensor.utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
```

**Implementation in header:** [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1673)

Source: [utensil.h:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1859) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1673) · [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1673) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1673) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1673)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_a6c1bf189d0b1acc"></a>
## `ut_lstm_backward_seq`

timestep (zero everywhere except where h_t is actually consumed — e.g. only the last slice populated for a many-to-one classifier that reads h_n). Accumulates into dW_ih/dW_hh/db; returns dx_seq [T,B,in].

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |
| `cache` | `@ut_lstm_seq_cache` | Array of per-step LSTM caches and its time-step count. † |
| `grad_h_seq` | `@ut_tensor` | [T,B,hidden], the external gradient contribution to h at each |
| `dW_ih` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dW_hh` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `db` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_backward_seq ( ut_lstm * l , ut_lstm_seq_cache * cache , ut_tensor * grad_h_seq , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_backward_seq`](../tensor.lm2#L1720):**

```lm2
tensor.utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
```

**Implementation in header:** [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1701)

Source: [utensil.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1981) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1701) · [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1701) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1701) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1701)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_7bc12295fea6f554"></a>
## `ut_lstm_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_lstm_cache` | Per-step saved input, prior hidden/cell states, gate activations, and new cell state. † |

```c
void ut_lstm_cache_free ( ut_lstm_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_cache_free`](../tensor.lm2#L2309):**

```lm2
tensor.utensil\ut_lstm_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2301)

Source: [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2301) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2301)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_a4d096f293fd92fe"></a>
## `ut_lstm_forward_seq`

cache may be NULL for an inference-only pass (no per-step gate state is kept, same as passing NULL to any other layer's _forward in this file). Returns h_seq [T,B,hidden]; writes the final state into *h_n/*c_n if given (both freshly owned tensors the caller must free).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |
| `x_seq` | `@ut_tensor` | [T,B,in]. h0/c0: [B,hidden], or NULL for a zero initial state. |
| `h0` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `c0` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `cache` | `@ut_lstm_seq_cache` | Array of per-step LSTM caches and its time-step count. † |
| `h_n` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `c_n` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_forward_seq ( ut_lstm * l , ut_tensor * x_seq , ut_tensor * h0 , ut_tensor * c0 , ut_lstm_seq_cache * cache , ut_tensor * * h_n , ut_tensor * * c_n )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_forward_seq`](../tensor.lm2#L1772):**

```lm2
tensor.utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
```

**Implementation in header:** [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1750)

Source: [utensil.h:1941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1941) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1750) · [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1750) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1750) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1750)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_92ec5eff87bb8ad3"></a>
## `ut_lstm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |

```c
void ut_lstm_free ( ut_lstm * l )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_free`](../tensor.lm2#L2296):**

```lm2
tensor.utensil\ut_lstm_free(input_l)
```

<a id="worked-capi_92ec5eff87bb8ad3"></a>
**LMX example · `ut_lstm_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    tensor.utensil\ut_lstm_free(l)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ut_lstm_free`.

**Implementation in header:** [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2287)

Source: [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2287) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2287)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9825136145cf75b9"></a>
## `ut_lstm_seq_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_lstm_seq_cache` | Array of per-step LSTM caches and its time-step count. † |

```c
void ut_lstm_seq_cache_free ( ut_lstm_seq_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_seq_cache_free`](../tensor.lm2#L2322):**

```lm2
tensor.utensil\ut_lstm_seq_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2314)

Source: [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2314) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2314)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_8122b140bc2822c5"></a>
## `ut_lstm_step`

state into *c_out:[B,hidden] (required; caller owns the returned tensor and typically feeds it back in as c_prev on the next step).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |
| `x` | `@ut_tensor` | [B,in], h_prev/c_prev:[B,hidden] -> returns h:[B,hidden], writes new cell |
| `h_prev` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `c_prev` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `c_out` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `cache` | `@ut_lstm_cache` | Per-step saved input, prior hidden/cell states, gate activations, and new cell state. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_step ( ut_lstm * l , ut_tensor * x , ut_tensor * h_prev , ut_tensor * c_prev , ut_tensor * * c_out , ut_lstm_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_step`](../tensor.lm2#L1745):**

```lm2
tensor.utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
```

**Implementation in header:** [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1725)

Source: [utensil.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1801) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1725) · [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1725) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1725) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1725)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e277d14a04d4b4e4"></a>
## `ut_matmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_matmul ( ut_tensor * a , ut_tensor * b )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_matmul`](../tensor.lm2#L2471):**

```lm2
tensor.utensil\ut_matmul(input_a input_b)
```

**Implementation in header:** [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

Source: [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)

<a id="scenario-more_science_utensil_matrix_product"></a>
**An Utensil matrix product**

Multiply the 2×2 matrices [[1,2],[3,4]] and [[2,0],[1,2]], with elements stored by rows.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/tensors_utensil.lm2"

UtensilMatrixProduct:
    return: int
    run:
        shape :[2]int [2, 2]
        [4]float:
            av := [1, 2, 3, 4]
            bv := [2, 0, 1, 2]
            expected := [4, 4, 10, 8]
        @tensor.utensil\ut_tensor:
            a := tensor.ut_from_data(2 @shape[0] @av[0] tensors_utensil.cpuDevice())
            b := tensor.ut_from_data(2 @shape[0] @bv[0] tensors_utensil.cpuDevice())
        standard.assert(a != 0 && b != 0)
        out :@tensor.utensil\ut_tensor tensor.ut_matmul(a b)
        standard.assert(out != 0)
        standard.assert(out\shape\ndim = 2 && out\shape\shape[0] = 2 && out\shape\shape[1] = 2)
        i :int 0
        while: i < 4
            standard.assert(out\data[i] = expected[i])
            i := i + 1
        tensor.ut_free(out)
        tensor.ut_free(b)
        tensor.ut_free(a)
        standard.puts("matrix product = [[4, 4], [10, 8]]")
        return: 0
```

The product is [[4,4],[10,8]]. Check every coordinate and release both input tensors and the separate result.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.lm3&lang=en&ref=main#line-1)


<a id="method-capi_adbce6f8dc6ef61d"></a>
## `ut_matmul_t`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `ta` | `native_bool` | Treat the left matrix operand as transposed. † |
| `tb` | `native_bool` | Treat the right matrix operand as transposed. † |

**LMX result type:** `@ut_tensor`.

```c
static ut_tensor * ut_matmul_t ( ut_tensor * a , ut_tensor * b , bool ta , bool tb )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_matmul_t`](../tensor.lm2#L2079):**

```lm2
tensor.utensil\ut_matmul_t(input_a input_b input_ta input_tb)
```

**Implementation in header:** [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2066)

Source: [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2066)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e8dccb2903cea976"></a>
## `ut_maxpool2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], max over each kh x kw window per channel |
| `kh` | `int` | Convolution or pooling kernel height in spatial elements. † |
| `kw` | `int` | Convolution or pooling kernel width in spatial elements. † |
| `stride` | `int` | Spatial step between adjacent windows. † |
| `pad` | `int` | Symmetric zero-padding width on each spatial side. † |
| `cache` | `@ut_maxpool2d_cache` | Selected maximum indices and original input dimensions used to route backward gradients. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_maxpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad , ut_maxpool2d_cache * cache )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_maxpool2d`](../tensor.lm2#L2041):**

```lm2
tensor.utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
```

**Implementation in header:** [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2024)

Source: [utensil.h:2642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2642) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2024) · [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2024) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2024)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_ba29f2833046dda4"></a>
## `ut_maxpool2d_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cache` | `@ut_maxpool2d_cache` | Selected maximum indices and original input dimensions used to route backward gradients. † |
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_maxpool2d_backward ( ut_maxpool2d_cache * cache , ut_tensor * grad_out )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_maxpool2d_backward`](../tensor.lm2#L1789):**

```lm2
tensor.utensil\ut_maxpool2d_backward(input_cache input_grad_out)
```

**Implementation in header:** [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1777)

Source: [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1777) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1777)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_2da7a865648580f4"></a>
## `ut_maxpool2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_maxpool2d_cache` | Selected maximum indices and original input dimensions used to route backward gradients. † |

```c
void ut_maxpool2d_cache_free ( ut_maxpool2d_cache * c )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_maxpool2d_cache_free`](../tensor.lm2#L2336):**

```lm2
tensor.utensil\ut_maxpool2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2327)

Source: [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2327) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2327)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_91e37f5c9f132766"></a>
## `ut_metal_ctx`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * ut_metal_ctx ( void )
```

**Native result:** `void *`.

**Call shape [`ut_metal_ctx`](../tensor.lm2#L2119):**

```lm2
tensor.utensil\ut_metal_ctx()
```

**Implementation in header — source variants:** [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2114) · [utensil.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-904) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2114)

Source: [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2114)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_39f1c95ba963d9cb"></a>
## `ut_mse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pred` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `target` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `grad_in` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `float`.

```c
float ut_mse ( ut_tensor * pred , ut_tensor * target , ut_tensor * grad_in )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `float`.

**Call shape [`ut_mse`](../tensor.lm2#L2530):**

```lm2
tensor.utensil\ut_mse(input_pred input_target input_grad_in)
```

**Implementation in header:** [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2519)

Source: [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2519)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_c7ddaab11bb2a9e5"></a>
## `ut_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_mul ( ut_tensor * a , ut_tensor * b )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_mul`](../tensor.lm2#L2481):**

```lm2
tensor.utensil\ut_mul(input_a input_b)
```

**Implementation in header:** [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

Source: [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_09ef332fb7fb77ea"></a>
## `ut_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_neg ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_neg`](../tensor.lm2#L2401):**

```lm2
tensor.utensil\ut_neg(input_a)
```

**Implementation in header:** [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_b6beaacb0d6c64bb"></a>
## `ut_randn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `@int` | Array of tensor dimension lengths. † |
| `mean` | `float` | Mean of the normal distribution used to initialize tensor values. † |
| `stddev` | `float` | Standard deviation of the normal initialization distribution. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_randn ( int ndim , int * dim , float mean , float stddev , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_randn`](../tensor.lm2#L1187):**

```lm2
tensor.utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
```

<a id="worked-capi_b6beaacb0d6c64bb"></a>
**LMX example · `ut_randn`**

Save the address returned by `ut_randn` and check it before accessing the data.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_randn(ndim dim mean stddev dev)
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1171)

Source: [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1171)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_0311d7424c879691"></a>
## `ut_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_relu ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu`](../tensor.lm2#L2410):**

```lm2
tensor.utensil\ut_relu(input_a)
```

**Implementation in header:** [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_1b06f42dcac6781d"></a>
## `ut_relu6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_relu6 ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu6`](../tensor.lm2#L2419):**

```lm2
tensor.utensil\ut_relu6(input_a)
```

**Implementation in header:** [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_7415e2194fd7b8de"></a>
## `ut_relu6_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `fwd_input` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_relu6_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu6_backward`](../tensor.lm2#L2505):**

```lm2
tensor.utensil\ut_relu6_backward(input_grad_out input_fwd_input)
```

**Implementation in header:** [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2495)

Source: [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2495)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_971eb252d9239dbf"></a>
## `ut_relu_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grad_out` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `fwd_input` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_relu_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu_backward`](../tensor.lm2#L2515):**

```lm2
tensor.utensil\ut_relu_backward(input_grad_out input_fwd_input)
```

**Implementation in header:** [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2495)

Source: [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2495)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_37b2071d37fb5f49"></a>
## `ut_reshape`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `ndim` | `int` | Number of entries in `dims`. † |
| `dims` | `const: @int` | New dimension lengths preserving the number of tensor elements. † |

```c
void ut_reshape ( ut_tensor * t , int ndim , const int * dims )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_reshape`](../tensor.lm2#L1908):**

```lm2
tensor.utensil\ut_reshape(input_t input_ndim input_dims)
```

**Implementation in header:** [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1896)

Source: [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1896)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_e856da260d74f016"></a>
## `ut_retain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_retain ( ut_tensor * t )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_retain`](../tensor.lm2#L2552):**

```lm2
tensor.utensil\ut_retain(input_t)
```

**Implementation in header:** [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2534)

Source: [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2534)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_baa56d9d476e3853"></a>
## `ut_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `s` | `float` | Scalar multiplier applied to every tensor element. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_scale ( ut_tensor * a , float s )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_scale`](../tensor.lm2#L1858):**

```lm2
tensor.utensil\ut_scale(input_a input_s)
```

**Implementation in header:** [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1847)

Source: [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1847)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_5512d57b6417827d"></a>
## `ut_sgd_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `n` | `int` | Number of parameter tensors attached to the optimizer. † |
| `lr` | `float` | Step size multiplying the optimizer's parameter updates. † |
| `mom` | `float` | Momentum coefficient blending the previous update with the current gradient. † |

**LMX result type:** `ut_sgd`.

```c
ut_sgd ut_sgd_alloc ( ut_tensor * * params , int n , float lr , float mom )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_sgd`.

**Call shape [`ut_sgd_alloc`](../tensor.lm2#L1385):**

```lm2
tensor.utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
```

**Implementation in header:** [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1371)

Source: [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1371)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_3272f0466d3f1099"></a>
## `ut_sgd_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_sgd` | SGD optimizer with parameters, gradient accumulators, optional momentum buffers, and learning rate. † |

```c
void ut_sgd_free ( ut_sgd * o )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_free`](../tensor.lm2#L2350):**

```lm2
tensor.utensil\ut_sgd_free(input_o)
```

<a id="worked-capi_3272f0466d3f1099"></a>
**LMX example · `ut_sgd_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    tensor.utensil\ut_sgd_free(o)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ut_sgd_free`.

**Implementation in header:** [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2341)

Source: [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2341)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_c74cadd544333d6f"></a>
## `ut_sgd_step`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_sgd` | SGD optimizer with parameters, gradient accumulators, optional momentum buffers, and learning rate. † |
| `clip` | `float` | Absolute per-element gradient limit applied before the parameter update. † |

```c
void ut_sgd_step ( ut_sgd * o , float clip )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_step`](../tensor.lm2#L1805):**

```lm2
tensor.utensil\ut_sgd_step(input_o input_clip)
```

**Implementation in header:** [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1794)

Source: [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1794)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_c623ee54b426341b"></a>
## `ut_sgd_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_sgd` | SGD optimizer with parameters, gradient accumulators, optional momentum buffers, and learning rate. † |

```c
void ut_sgd_zero ( ut_sgd * o )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_zero`](../tensor.lm2#L2360):**

```lm2
tensor.utensil\ut_sgd_zero(input_o)
```

**Implementation in header:** [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2341)

Source: [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2341)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_dcdb4f3d7d3283e1"></a>
## `ut_shape_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const: @int` | Array of tensor dimension lengths. † |

**LMX result type:** `ut_shape`.

```c
ut_shape ut_shape_new ( int ndim , const int * dim )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_shape`.

**Call shape [`ut_shape_new`](../tensor.lm2#L1022):**

```lm2
tensor.utensil\ut_shape_new(input_ndim input_dim)
```

**Implementation in header:** [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1011)

Source: [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1011)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_ca8baa0b3489ccb5"></a>
## `ut_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_sigmoid ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_sigmoid`](../tensor.lm2#L2428):**

```lm2
tensor.utensil\ut_sigmoid(input_a)
```

**Implementation in header:** [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_6b31a9e74566d319"></a>
## `ut_softmax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dim` | `int` | Tensor dimension over which values are normalized by softmax. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_softmax ( ut_tensor * t , int dim )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_softmax`](../tensor.lm2#L1874):**

```lm2
tensor.utensil\ut_softmax(input_t input_dim)
```

**Implementation in header:** [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1863)

Source: [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1863)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_cc64f09763cab961"></a>
## `ut_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_sub ( ut_tensor * a , ut_tensor * b )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_sub`](../tensor.lm2#L2491):**

```lm2
tensor.utensil\ut_sub(input_a input_b)
```

**Implementation in header:** [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

Source: [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2441)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_16a0c5871a4194d9"></a>
## `ut_sync_cpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_sync_cpu ( ut_tensor * t )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sync_cpu`](../tensor.lm2#L2573):**

```lm2
tensor.utensil\ut_sync_cpu(input_t)
```

**Implementation in header:** [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

Source: [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_f86d061c889c1f2e"></a>
## `ut_sync_gpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_sync_gpu ( ut_tensor * t )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sync_gpu`](../tensor.lm2#L2582):**

```lm2
tensor.utensil\ut_sync_gpu(input_t)
```

**Implementation in header:** [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

Source: [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2556)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_702e99d31a2cff30"></a>
## `ut_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_tanh ( ut_tensor * a )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_tanh`](../tensor.lm2#L2437):**

```lm2
tensor.utensil\ut_tanh(input_a)
```

**Implementation in header:** [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

Source: [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2365)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_67a6f7bf3b9345ba"></a>
## `ut_to_device`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

```c
void ut_to_device ( ut_tensor * t , ut_dev dev )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_to_device`](../tensor.lm2#L2094):**

```lm2
tensor.utensil\ut_to_device(input_t input_dev)
```

**Implementation in header:** [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2084)

Source: [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2084)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_9f400dfdb6cb70cf"></a>
## `ut_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `dim0` | `int` | One of the two tensor dimensions exchanged by the transpose. † |
| `dim1` | `int` | One of the two tensor dimensions exchanged by the transpose. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_transpose ( ut_tensor * t , int dim0 , int dim1 )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_transpose`](../tensor.lm2#L1941):**

```lm2
tensor.utensil\ut_transpose(input_t input_dim0 input_dim1)
```

**Implementation in header:** [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:1929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1929)

Source: [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:1929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1929)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)


<a id="method-capi_28e70ff3070ea79c"></a>
## `ut_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const: @int` | Array of tensor dimension lengths. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_view ( ut_tensor * t , int ndim , const int * dim )
```

**Build requirements**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_view`](../tensor.lm2#L1892):**

```lm2
tensor.utensil\ut_view(input_t input_ndim input_dim)
```

**Implementation in header:** [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1879)

Source: [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1879)

[Explore: How tensors, layers and learning turn examples into neural-network answers](../../../../html/read.html?doc=html/reading/neural-networks.en.md&lang=en)
