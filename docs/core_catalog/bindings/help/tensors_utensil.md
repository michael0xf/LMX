# tensors:utensil — method reference

Pinned source version: `pinned upstream snapshot 2026-07-13`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `ut_mse`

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

**Call shape [`ew_add`](../tensor.lm2#L1297):**

```lm2
tensor\utensil\ew_add(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

Source: [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1155 (utensil: ew_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)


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

**Call shape [`ew_binary`](../tensor.lm2#L2177):**

```lm2
tensor\utensil\ew_binary(input_a input_b input_kern input_fn)
```

**Implementation in header:** [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)

Source: [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1182 (utensil: ew_binary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182) · [LMX adapter: tensor.lm2:2161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2161)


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

**Call shape [`ew_div`](../tensor.lm2#L1309):**

```lm2
tensor\utensil\ew_div(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

Source: [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1164 (utensil: ew_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)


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

**Call shape [`ew_exp`](../tensor.lm2#L1350):**

```lm2
tensor\utensil\ew_exp(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1134 (utensil: ew_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_hardsigmoid`](../tensor.lm2#L1361):**

```lm2
tensor\utensil\ew_hardsigmoid(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1149 (utensil: ew_hardsigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_hardswish`](../tensor.lm2#L1372):**

```lm2
tensor\utensil\ew_hardswish(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1152 (utensil: ew_hardswish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_mul`](../tensor.lm2#L1321):**

```lm2
tensor\utensil\ew_mul(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

Source: [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1161 (utensil: ew_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)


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

**Call shape [`ew_neg`](../tensor.lm2#L1383):**

```lm2
tensor\utensil\ew_neg(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1131 (utensil: ew_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_relu`](../tensor.lm2#L1394):**

```lm2
tensor\utensil\ew_relu(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1143 (utensil: ew_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_relu6`](../tensor.lm2#L1405):**

```lm2
tensor\utensil\ew_relu6(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1146 (utensil: ew_relu6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_sigmoid`](../tensor.lm2#L1416):**

```lm2
tensor\utensil\ew_sigmoid(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1137 (utensil: ew_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_sub`](../tensor.lm2#L1333):**

```lm2
tensor\utensil\ew_sub(input_out input_a input_b input_n)
```

**Implementation in header:** [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

Source: [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1158 (utensil: ew_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158) · [LMX adapter: tensor.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1283)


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

**Call shape [`ew_tanh`](../tensor.lm2#L1427):**

```lm2
tensor\utensil\ew_tanh(input_out input_a input_n)
```

**Implementation in header:** [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

Source: [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1140 (utensil: ew_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140) · [LMX adapter: tensor.lm2:1338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1338)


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

**Call shape [`ew_unary`](../tensor.lm2#L1917):**

```lm2
tensor\utensil\ew_unary(input_a input_kern input_fn)
```

**Implementation in header:** [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)

Source: [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1167 (utensil: ew_unary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167) · [LMX adapter: tensor.lm2:1903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1903)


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

**Call shape [`gemm`](../tensor.lm2#L1050):**

```lm2
tensor\utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
```

**Implementation in header:** [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)

Source: [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1235 (utensil: gemm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235) · [LMX adapter: tensor.lm2:1028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1028)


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

**Call shape [`ut_adam_alloc`](../tensor.lm2#L1473):**

```lm2
tensor\utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
```

**Implementation in header:** [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)

Source: [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2879 (utensil: ut_adam_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879) · [LMX adapter: tensor.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1452)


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

**Call shape [`ut_adam_free`](../tensor.lm2#L2251):**

```lm2
tensor\utensil\ut_adam_free(input_o)
```

**Implementation in header:** [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)

Source: [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2924 (utensil: ut_adam_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924) · [LMX adapter: tensor.lm2:2242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2242)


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

**Call shape [`ut_adam_step`](../tensor.lm2#L1489):**

```lm2
tensor\utensil\ut_adam_step(input_o input_clip)
```

**Implementation in header:** [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)

Source: [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2898 (utensil: ut_adam_step)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898) · [LMX adapter: tensor.lm2:1478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1478)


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

**Call shape [`ut_add`](../tensor.lm2#L2570):**

```lm2
tensor\utensil\ut_add(input_a input_b)
```

**Implementation in header:** [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

Source: [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1209 (utensil: ut_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)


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

**Call shape [`ut_alloc`](../tensor.lm2#L1104):**

```lm2
tensor\utensil\ut_alloc(input_ndim input_dim input_dev)
```

**Implementation in header:** [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)

Source: [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:993 (utensil: ut_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993) · [LMX adapter: tensor.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1091)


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

**Call shape [`ut_avgpool2d`](../tensor.lm2#L2059):**

```lm2
tensor\utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

Source: [utensil.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2689) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041) · [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2691 (utensil: ut_avgpool2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)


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

**Call shape [`ut_avgpool2d_backward`](../tensor.lm2#L2131):**

```lm2
tensor\utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)

Source: [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2713 (utensil: ut_avgpool2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713) · [LMX adapter: tensor.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2106)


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

**Call shape [`ut_batchnorm2d_alloc`](../tensor.lm2#L1263):**

```lm2
tensor\utensil\ut_batchnorm2d_alloc(input_c input_dev)
```

**Implementation in header:** [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)

Source: [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2373 (utensil: ut_batchnorm2d_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373) · [LMX adapter: tensor.lm2:1252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1252)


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

**Call shape [`ut_batchnorm2d_backward`](../tensor.lm2#L1513):**

```lm2
tensor\utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)

Source: [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2497 (utensil: ut_batchnorm2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497) · [LMX adapter: tensor.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1494)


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

**Call shape [`ut_batchnorm2d_cache_free`](../tensor.lm2#L2279):**

```lm2
tensor\utensil\ut_batchnorm2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)

Source: [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2573 (utensil: ut_batchnorm2d_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573) · [LMX adapter: tensor.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2270)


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

**Call shape [`ut_batchnorm2d_forward`](../tensor.lm2#L1538):**

```lm2
tensor\utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
```

**Implementation in header:** [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)

Source: [utensil.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2389) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518) · [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-112) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2392 (utensil: ut_batchnorm2d_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392) · [LMX adapter: tensor.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1518)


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

**Call shape [`ut_batchnorm2d_free`](../tensor.lm2#L2265):**

```lm2
tensor\utensil\ut_batchnorm2d_free(input_l)
```

**Implementation in header:** [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)

Source: [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-103) · [LMX adapter: tensor.lm2:2256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2577 (utensil: ut_batchnorm2d_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577) · [LMX adapter: tensor.lm2:2256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2256)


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

**Call shape [`ut_clone`](../tensor.lm2#L2665):**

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

**Implementation in header:** [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

Source: [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1027 (utensil: ut_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)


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

**Call shape [`ut_col2im`](../tensor.lm2#L2102):**

```lm2
tensor\utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)

Source: [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1636 (utensil: ut_col2im)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636) · [LMX adapter: tensor.lm2:2077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2077)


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

**Call shape [`ut_conv1d_alloc`](../tensor.lm2#L1183):**

```lm2
tensor\utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)

Source: [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1676 (utensil: ut_conv1d_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676) · [LMX adapter: tensor.lm2:1162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1162)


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

**Call shape [`ut_conv1d_backward`](../tensor.lm2#L1561):**

```lm2
tensor\utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)

Source: [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1723 (utensil: ut_conv1d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1543)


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

**Call shape [`ut_conv1d_cache_free`](../tensor.lm2#L2306):**

```lm2
tensor\utensil\ut_conv1d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)

Source: [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:2298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1768 (utensil: ut_conv1d_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768) · [LMX adapter: tensor.lm2:2298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2298)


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

**Call shape [`ut_conv1d_forward`](../tensor.lm2#L1580):**

```lm2
tensor\utensil\ut_conv1d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)

Source: [utensil.h:1684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1684) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566) · [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-57) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1685 (utensil: ut_conv1d_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685) · [LMX adapter: tensor.lm2:1566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1566)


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

**Call shape [`ut_conv1d_free`](../tensor.lm2#L2293):**

```lm2
tensor\utensil\ut_conv1d_free(input_l)
```

**Implementation in header:** [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)

Source: [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-51) · [LMX adapter: tensor.lm2:2284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1772 (utensil: ut_conv1d_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772) · [LMX adapter: tensor.lm2:2284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2284)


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

**Call shape [`ut_conv2d_alloc`](../tensor.lm2#L1132):**

```lm2
tensor\utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

Source: [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2023 (utensil: ut_conv2d_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1109)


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

**Call shape [`ut_conv2d_backward`](../tensor.lm2#L1603):**

```lm2
tensor\utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)

Source: [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:1585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:1585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2110 (utensil: ut_conv2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110) · [LMX adapter: tensor.lm2:1585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1585)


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

**Call shape [`ut_conv2d_cache_free`](../tensor.lm2#L2333):**

```lm2
tensor\utensil\ut_conv2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)

Source: [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2196 (utensil: ut_conv2d_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196) · [LMX adapter: tensor.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2325)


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

**Call shape [`ut_conv2d_forward`](../tensor.lm2#L1622):**

```lm2
tensor\utensil\ut_conv2d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)

Source: [utensil.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2032) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608) · [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-88) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2033 (utensil: ut_conv2d_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033) · [LMX adapter: tensor.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1608)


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

**Call shape [`ut_conv2d_free`](../tensor.lm2#L2320):**

```lm2
tensor\utensil\ut_conv2d_free(input_l)
```

**Implementation in header:** [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)

Source: [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-81) · [LMX adapter: tensor.lm2:2311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2201 (utensil: ut_conv2d_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201) · [LMX adapter: tensor.lm2:2311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2311)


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

**Call shape [`ut_cross_entropy`](../tensor.lm2#L1935):**

```lm2
tensor\utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
```

**Implementation in header:** [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)

Source: [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2784 (utensil: ut_cross_entropy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784) · [LMX adapter: tensor.lm2:1922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1922)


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

**Call shape [`ut_div`](../tensor.lm2#L2580):**

```lm2
tensor\utensil\ut_div(input_a input_b)
```

**Implementation in header:** [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

Source: [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1212 (utensil: ut_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)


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

**Call shape [`ut_dwconv2d_alloc`](../tensor.lm2#L1158):**

```lm2
tensor\utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Implementation in header:** [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)

Source: [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2213 (utensil: ut_dwconv2d_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213) · [LMX adapter: tensor.lm2:1137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1137)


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

**Call shape [`ut_dwconv2d_backward`](../tensor.lm2#L1644):**

```lm2
tensor\utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)

Source: [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2283 (utensil: ut_dwconv2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283) · [LMX adapter: tensor.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1627)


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

**Call shape [`ut_dwconv2d_cache_free`](../tensor.lm2#L2359):**

```lm2
tensor\utensil\ut_dwconv2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)

Source: [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:2351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2361 (utensil: ut_dwconv2d_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361) · [LMX adapter: tensor.lm2:2351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2351)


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

**Call shape [`ut_dwconv2d_forward`](../tensor.lm2#L1664):**

```lm2
tensor\utensil\ut_dwconv2d_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)

Source: [utensil.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2221) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649) · [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-99) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2224 (utensil: ut_dwconv2d_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224) · [LMX adapter: tensor.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1649)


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

**Call shape [`ut_dwconv2d_free`](../tensor.lm2#L2346):**

```lm2
tensor\utensil\ut_dwconv2d_free(input_l)
```

**Implementation in header:** [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)

Source: [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-93) · [LMX adapter: tensor.lm2:2338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2365 (utensil: ut_dwconv2d_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365) · [LMX adapter: tensor.lm2:2338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2338)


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

**Call shape [`ut_exp`](../tensor.lm2#L2492):**

```lm2
tensor\utensil\ut_exp(input_a)
```

**Implementation in header:** [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1202 (utensil: ut_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_free`](../tensor.lm2#L2686):**

```lm2
tensor\utensil\ut_free(input_t)
```

**Implementation in header:** [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

Source: [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1035 (utensil: ut_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)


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

**Call shape [`ut_from_data`](../tensor.lm2#L1086):**

```lm2
tensor\utensil\ut_from_data(input_ndim input_dim input_data input_dev)
```

**Implementation in header:** [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)

Source: [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1020 (utensil: ut_from_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020) · [LMX adapter: tensor.lm2:1071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1071)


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

**Call shape [`ut_global_avgpool2d`](../tensor.lm2#L2719):**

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

**Implementation in header:** [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)

Source: [utensil.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2582) · [LMX adapter: tensor.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708) · [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2588 (utensil: ut_global_avgpool2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588) · [LMX adapter: tensor.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2708)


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

**Call shape [`ut_global_avgpool2d_backward`](../tensor.lm2#L2019):**

```lm2
tensor\utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
```

**Implementation in header:** [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)

Source: [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2615 (utensil: ut_global_avgpool2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615) · [LMX adapter: tensor.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2006)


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

**Call shape [`ut_hardsigmoid`](../tensor.lm2#L2501):**

```lm2
tensor\utensil\ut_hardsigmoid(input_a)
```

**Implementation in header:** [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1207 (utensil: ut_hardsigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_hardswish`](../tensor.lm2#L2510):**

```lm2
tensor\utensil\ut_hardswish(input_a)
```

**Implementation in header:** [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1208 (utensil: ut_hardswish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_im2col`](../tensor.lm2#L2072):**

```lm2
tensor\utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
```

**Implementation in header:** [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

Source: [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1598 (utensil: ut_im2col)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598) · [LMX adapter: tensor.lm2:2041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2041)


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

**Call shape [`ut_index`](../tensor.lm2#L2228):**

```lm2
tensor\utensil\ut_index(input_s input_idx)
```

**Implementation in header:** [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)

Source: [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:938 (utensil: ut_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938) · [LMX adapter: tensor.lm2:2217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2217)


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

**Call shape [`ut_layernorm_alloc`](../tensor.lm2#L1278):**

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

**Implementation in header:** [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)

Source: [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1430 (utensil: ut_layernorm_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430) · [LMX adapter: tensor.lm2:1267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1267)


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

**Call shape [`ut_layernorm_backward`](../tensor.lm2#L1688):**

```lm2
tensor\utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)

Source: [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1526 (utensil: ut_layernorm_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526) · [LMX adapter: tensor.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1669)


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

**Call shape [`ut_layernorm_cache_free`](../tensor.lm2#L2387):**

```lm2
tensor\utensil\ut_layernorm_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)

Source: [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:2378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1585 (utensil: ut_layernorm_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585) · [LMX adapter: tensor.lm2:2378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2378)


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

**Call shape [`ut_layernorm_forward`](../tensor.lm2#L1708):**

```lm2
tensor\utensil\ut_layernorm_forward(input_l input_x input_cache)
```

**Implementation in header:** [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)

Source: [utensil.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1445) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693) · [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-45) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1446 (utensil: ut_layernorm_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446) · [LMX adapter: tensor.lm2:1693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1693)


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

**Call shape [`ut_layernorm_free`](../tensor.lm2#L2373):**

```lm2
tensor\utensil\ut_layernorm_free(input_l)
```

**Implementation in header:** [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)

Source: [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-38) · [LMX adapter: tensor.lm2:2364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1589 (utensil: ut_layernorm_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589) · [LMX adapter: tensor.lm2:2364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2364)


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

**Call shape [`ut_linear_alloc`](../tensor.lm2#L1203):**

```lm2
tensor\utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
```

**Implementation in header:** [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)

Source: [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1330 (utensil: ut_linear_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330) · [LMX adapter: tensor.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1188)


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

**Call shape [`ut_linear_backward`](../tensor.lm2#L1747):**

```lm2
tensor\utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
```

**Implementation in header:** [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)

Source: [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1362 (utensil: ut_linear_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362) · [LMX adapter: tensor.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1730)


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

**Call shape [`ut_linear_forward`](../tensor.lm2#L1725):**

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

**Implementation in header:** [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)

Source: [utensil.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1337) · [LMX adapter: tensor.lm2:1713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713) · [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:1713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1339 (utensil: ut_linear_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339) · [LMX adapter: tensor.lm2:1713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1713)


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

**Call shape [`ut_linear_free`](../tensor.lm2#L2400):**

```lm2
tensor\utensil\ut_linear_free(input_l)
```

**Implementation in header:** [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)

Source: [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-32) · [LMX adapter: tensor.lm2:2392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1385 (utensil: ut_linear_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385) · [LMX adapter: tensor.lm2:2392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2392)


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

**Call shape [`ut_lstm_alloc`](../tensor.lm2#L1225):**

```lm2
tensor\utensil\ut_lstm_alloc(input_in input_hidden input_dev)
```

**Implementation in header:** [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)

Source: [utensil.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1777) · [LMX adapter: tensor.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208) · [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1787 (utensil: ut_lstm_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787) · [LMX adapter: tensor.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1208)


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

**Call shape [`ut_lstm_backward`](../tensor.lm2#L1781):**

```lm2
tensor\utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
```

**Implementation in header:** [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)

Source: [utensil.h:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1859) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752) · [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1864 (utensil: ut_lstm_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864) · [LMX adapter: tensor.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1752)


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

**Call shape [`ut_lstm_backward_seq`](../tensor.lm2#L1808):**

```lm2
tensor\utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
```

**Implementation in header:** [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)

Source: [utensil.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1981) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786) · [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1985 (utensil: ut_lstm_backward_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985) · [LMX adapter: tensor.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1786)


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

**Call shape [`ut_lstm_cache_free`](../tensor.lm2#L2427):**

```lm2
tensor\utensil\ut_lstm_cache_free(input_c)
```

**Implementation in header:** [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)

Source: [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:2419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1931 (utensil: ut_lstm_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931) · [LMX adapter: tensor.lm2:2419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2419)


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

**Call shape [`ut_lstm_forward_seq`](../tensor.lm2#L1865):**

```lm2
tensor\utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
```

**Implementation in header:** [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)

Source: [utensil.h:1941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1941) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840) · [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1946 (utensil: ut_lstm_forward_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946) · [LMX adapter: tensor.lm2:1840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1840)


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

**Call shape [`ut_lstm_free`](../tensor.lm2#L2414):**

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

**Implementation in header:** [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)

Source: [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1936 (utensil: ut_lstm_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936) · [LMX adapter: tensor.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2405)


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

**Call shape [`ut_lstm_seq_cache_free`](../tensor.lm2#L2440):**

```lm2
tensor\utensil\ut_lstm_seq_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)

Source: [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-76) · [LMX adapter: tensor.lm2:2432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2013 (utensil: ut_lstm_seq_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013) · [LMX adapter: tensor.lm2:2432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2432)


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

**Call shape [`ut_lstm_step`](../tensor.lm2#L1835):**

```lm2
tensor\utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
```

**Implementation in header:** [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)

Source: [utensil.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1801) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813) · [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-71) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-62) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1804 (utensil: ut_lstm_step)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804) · [LMX adapter: tensor.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1813)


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

**Call shape [`ut_matmul`](../tensor.lm2#L2590):**

```lm2
tensor\utensil\ut_matmul(input_a input_b)
```

**Implementation in header:** [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

Source: [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1250 (utensil: ut_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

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

**Call shape [`ut_matmul_t`](../tensor.lm2#L2197):**

```lm2
tensor\utensil\ut_matmul_t(input_a input_b input_ta input_tb)
```

**Implementation in header:** [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)

Source: [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1301 (utensil: ut_matmul_t)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301) · [LMX adapter: tensor.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2182)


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

**Call shape [`ut_maxpool2d`](../tensor.lm2#L2156):**

```lm2
tensor\utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
```

**Implementation in header:** [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)

Source: [utensil.h:2642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2642) · [LMX adapter: tensor.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136) · [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2643 (utensil: ut_maxpool2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643) · [LMX adapter: tensor.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2136)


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

**Call shape [`ut_maxpool2d_backward`](../tensor.lm2#L1882):**

```lm2
tensor\utensil\ut_maxpool2d_backward(input_cache input_grad_out)
```

**Implementation in header:** [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)

Source: [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2675 (utensil: ut_maxpool2d_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1870)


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

**Call shape [`ut_maxpool2d_cache_free`](../tensor.lm2#L2454):**

```lm2
tensor\utensil\ut_maxpool2d_cache_free(input_c)
```

**Implementation in header:** [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)

Source: [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-117) · [LMX adapter: tensor.lm2:2445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2684 (utensil: ut_maxpool2d_cache_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684) · [LMX adapter: tensor.lm2:2445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2445)


<a id="method-capi_91e37f5c9f132766"></a>
## `ut_metal_ctx`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * ut_metal_ctx ( void )
```

**Native result:** `void *`.

**Call shape [`ut_metal_ctx`](../tensor.lm2#L2237):**

```lm2
tensor\utensil\ut_metal_ctx()
```

**Implementation in header — source variants:** [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232) · [utensil.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-904) · [LMX adapter: tensor.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)

Source: [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:887 (utensil: ut_metal_ctx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [LMX adapter: tensor.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2232)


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

**Call shape [`ut_mse`](../tensor.lm2#L2652):**

```lm2
tensor\utensil\ut_mse(input_pred input_target input_grad_in)
```

**Implementation in header:** [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)

Source: [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2808 (utensil: ut_mse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808) · [LMX adapter: tensor.lm2:2639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2639)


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

**Call shape [`ut_mul`](../tensor.lm2#L2600):**

```lm2
tensor\utensil\ut_mul(input_a input_b)
```

**Implementation in header:** [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

Source: [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1211 (utensil: ut_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)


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

**Call shape [`ut_neg`](../tensor.lm2#L2519):**

```lm2
tensor\utensil\ut_neg(input_a)
```

**Implementation in header:** [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1201 (utensil: ut_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_randn`](../tensor.lm2#L1247):**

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

**Implementation in header:** [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)

Source: [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1007 (utensil: ut_randn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007) · [LMX adapter: tensor.lm2:1230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1230)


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

**Call shape [`ut_relu`](../tensor.lm2#L2528):**

```lm2
tensor\utensil\ut_relu(input_a)
```

**Implementation in header:** [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1205 (utensil: ut_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_relu6`](../tensor.lm2#L2537):**

```lm2
tensor\utensil\ut_relu6(input_a)
```

**Implementation in header:** [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1206 (utensil: ut_relu6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_relu6_backward`](../tensor.lm2#L2625):**

```lm2
tensor\utensil\ut_relu6_backward(input_grad_out input_fwd_input)
```

**Implementation in header:** [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

Source: [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1409 (utensil: ut_relu6_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)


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

**Call shape [`ut_relu_backward`](../tensor.lm2#L2635):**

```lm2
tensor\utensil\ut_relu_backward(input_grad_out input_fwd_input)
```

**Implementation in header:** [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

Source: [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1390 (utensil: ut_relu_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390) · [LMX adapter: tensor.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2614)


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

**Call shape [`ut_reshape`](../tensor.lm2#L2001):**

```lm2
tensor\utensil\ut_reshape(input_t input_ndim input_dims)
```

**Implementation in header:** [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)

Source: [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1067 (utensil: ut_reshape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067) · [LMX adapter: tensor.lm2:1989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1989)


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

**Call shape [`ut_retain`](../tensor.lm2#L2674):**

```lm2
tensor\utensil\ut_retain(input_t)
```

**Implementation in header:** [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

Source: [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1052 (utensil: ut_retain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052) · [LMX adapter: tensor.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2656)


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

**Call shape [`ut_scale`](../tensor.lm2#L1951):**

```lm2
tensor\utensil\ut_scale(input_a input_s)
```

**Implementation in header:** [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)

Source: [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1213 (utensil: ut_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213) · [LMX adapter: tensor.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1940)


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

**Call shape [`ut_sgd_alloc`](../tensor.lm2#L1447):**

```lm2
tensor\utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
```

**Implementation in header:** [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)

Source: [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2826 (utensil: ut_sgd_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826) · [LMX adapter: tensor.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1432)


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

**Call shape [`ut_sgd_free`](../tensor.lm2#L2468):**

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

**Implementation in header:** [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

Source: [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2869 (utensil: ut_sgd_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)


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

**Call shape [`ut_sgd_step`](../tensor.lm2#L1898):**

```lm2
tensor\utensil\ut_sgd_step(input_o input_clip)
```

**Implementation in header:** [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)

Source: [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2849 (utensil: ut_sgd_step)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849) · [LMX adapter: tensor.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1887)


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

**Call shape [`ut_sgd_zero`](../tensor.lm2#L2478):**

```lm2
tensor\utensil\ut_sgd_zero(input_o)
```

**Implementation in header:** [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

Source: [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2844 (utensil: ut_sgd_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844) · [LMX adapter: tensor.lm2:2459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2459)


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

**Call shape [`ut_shape_new`](../tensor.lm2#L1066):**

```lm2
tensor\utensil\ut_shape_new(input_ndim input_dim)
```

**Implementation in header:** [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)

Source: [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:932 (utensil: ut_shape_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932) · [LMX adapter: tensor.lm2:1055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1055)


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

**Call shape [`ut_sigmoid`](../tensor.lm2#L2546):**

```lm2
tensor\utensil\ut_sigmoid(input_a)
```

**Implementation in header:** [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1203 (utensil: ut_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_softmax`](../tensor.lm2#L1967):**

```lm2
tensor\utensil\ut_softmax(input_t input_dim)
```

**Implementation in header:** [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)

Source: [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:2739 (utensil: ut_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739) · [LMX adapter: tensor.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1956)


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

**Call shape [`ut_sub`](../tensor.lm2#L2610):**

```lm2
tensor\utensil\ut_sub(input_a input_b)
```

**Implementation in header:** [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

Source: [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1210 (utensil: ut_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210) · [LMX adapter: tensor.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2559)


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

**Call shape [`ut_sync_cpu`](../tensor.lm2#L2695):**

```lm2
tensor\utensil\ut_sync_cpu(input_t)
```

**Implementation in header:** [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

Source: [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:944 (utensil: ut_sync_cpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)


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

**Call shape [`ut_sync_gpu`](../tensor.lm2#L2704):**

```lm2
tensor\utensil\ut_sync_gpu(input_t)
```

**Implementation in header:** [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

Source: [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:959 (utensil: ut_sync_gpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959) · [LMX adapter: tensor.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2678)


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

**Call shape [`ut_tanh`](../tensor.lm2#L2555):**

```lm2
tensor\utensil\ut_tanh(input_a)
```

**Implementation in header:** [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

Source: [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1204 (utensil: ut_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204) · [LMX adapter: tensor.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2483)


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

**Call shape [`ut_to_device`](../tensor.lm2#L2212):**

```lm2
tensor\utensil\ut_to_device(input_t input_dev)
```

**Implementation in header:** [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)

Source: [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:965 (utensil: ut_to_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965) · [LMX adapter: tensor.lm2:2202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2202)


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

**Call shape [`ut_transpose`](../tensor.lm2#L2036):**

```lm2
tensor\utensil\ut_transpose(input_t input_dim0 input_dim1)
```

**Implementation in header:** [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)

Source: [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1073 (utensil: ut_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073) · [LMX adapter: tensor.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-2023)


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

**Call shape [`ut_view`](../tensor.lm2#L1985):**

```lm2
tensor\utensil\ut_view(input_t input_ndim input_dim)
```

**Implementation in header:** [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)

Source: [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: utensil.h:1054 (utensil: ut_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054) · [LMX adapter: tensor.lm2:1972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-1972)
