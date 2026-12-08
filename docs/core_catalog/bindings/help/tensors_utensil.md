# tensors:utensil — method reference

Pinned source version: `pinned upstream snapshot 2026-07-13`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e871f22b6286960e"></a>
## `ew_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `b` | `const_float_ptr` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_add ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_add`](../tensor.lm2#L1293):**

```lm2
tensor\utensil\ew_add(input_out input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1155)

Source: [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_add](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)


<a id="method-capi_085c65e734954d94"></a>
## `ew_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `b` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `kern` | `const_char_ptr` | Metal compute-kernel name used for the GPU elementwise implementation. † |
| `fn` | `ew_binary_fn_callback` | CPU fallback function receiving output, input array(s), and element count. † |

**LMX result type:** `@ut_tensor`.

```c
static ut_tensor * ew_binary ( ut_tensor * a , ut_tensor * b , const char * kern , void ( * fn ) ( float * , const float * , const float * , int ) )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ew_binary`](../tensor.lm2#L2150):**

```lm2
tensor\utensil\ew_binary(input_a input_b input_kern input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1182)

Source: [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_binary](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)


<a id="method-capi_4fd522c4c1c363b1"></a>
## `ew_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `b` | `const_float_ptr` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_div ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_div`](../tensor.lm2#L1305):**

```lm2
tensor\utensil\ew_div(input_out input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1164)

Source: [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_div](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)


<a id="method-capi_6dd67b0735212499"></a>
## `ew_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_exp ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_exp`](../tensor.lm2#L1346):**

```lm2
tensor\utensil\ew_exp(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1134)

Source: [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_exp](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)


<a id="method-capi_865df414a4cd29bf"></a>
## `ew_hardsigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_hardsigmoid ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_hardsigmoid`](../tensor.lm2#L1357):**

```lm2
tensor\utensil\ew_hardsigmoid(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1149)

Source: [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_hardsigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)


<a id="method-capi_2d6ff3fb9a1a2678"></a>
## `ew_hardswish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_hardswish ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_hardswish`](../tensor.lm2#L1368):**

```lm2
tensor\utensil\ew_hardswish(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1152)

Source: [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_hardswish](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)


<a id="method-capi_02ce32afc8026286"></a>
## `ew_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `b` | `const_float_ptr` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_mul ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_mul`](../tensor.lm2#L1317):**

```lm2
tensor\utensil\ew_mul(input_out input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1161)

Source: [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_mul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)


<a id="method-capi_267b0ee571ca14e8"></a>
## `ew_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_neg ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_neg`](../tensor.lm2#L1379):**

```lm2
tensor\utensil\ew_neg(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1131)

Source: [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_neg](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)


<a id="method-capi_cc68fae88512fecc"></a>
## `ew_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_relu ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_relu`](../tensor.lm2#L1390):**

```lm2
tensor\utensil\ew_relu(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1143)

Source: [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_relu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)


<a id="method-capi_0ad7f5b083f9a609"></a>
## `ew_relu6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_relu6 ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_relu6`](../tensor.lm2#L1401):**

```lm2
tensor\utensil\ew_relu6(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1146)

Source: [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_relu6](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)


<a id="method-capi_0c60b894c8c18922"></a>
## `ew_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_sigmoid ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_sigmoid`](../tensor.lm2#L1412):**

```lm2
tensor\utensil\ew_sigmoid(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1137)

Source: [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_sigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)


<a id="method-capi_6f1f2850407cd481"></a>
## `ew_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Storage for the result produced by the operation. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `b` | `const_float_ptr` | Second input float array; subtraction and division use a minus b and a divided by b. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_sub ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_sub`](../tensor.lm2#L1329):**

```lm2
tensor\utensil\ew_sub(input_out input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1158)

Source: [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_sub](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)


<a id="method-capi_c105a1a0a4fdc4f8"></a>
## `ew_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@float` | Destination array receiving the elementwise transformed values. † |
| `a` | `const_float_ptr` | First or sole input float array for the elementwise operation. † |
| `n` | `int` | Number of float elements to process. † |

```c
static void ew_tanh ( float * out , const float * a , int n )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ew_tanh`](../tensor.lm2#L1423):**

```lm2
tensor\utensil\ew_tanh(input_out input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1140)

Source: [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_tanh](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)


<a id="method-capi_2b46ff4a774d494d"></a>
## `ew_unary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `kern` | `const_char_ptr` | Metal compute-kernel name used for the GPU elementwise implementation. † |
| `fn` | `ew_unary_fn_callback` | CPU fallback function receiving output, input array(s), and element count. † |

**LMX result type:** `@ut_tensor`.

```c
static ut_tensor * ew_unary ( ut_tensor * a , const char * kern , void ( * fn ) ( float * , const float * , int ) )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ew_unary`](../tensor.lm2#L1892):**

```lm2
tensor\utensil\ew_unary(input_a input_kern input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1167)

Source: [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ew_unary](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)


<a id="method-capi_0b91f3608b77d01b"></a>
## `gemm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_float_ptr` | Left matrix operand of C = op(A) × op(B). † |
| `b` | `const_float_ptr` | Right matrix operand of C = op(A) × op(B). † |
| `c` | `@float` | Destination matrix for the product. † |
| `m` | `int` | Number of rows of the output matrix. † |
| `n` | `int` | Number of columns of the output matrix. † |
| `k` | `int` | Shared inner dimension of the matrix product. † |
| `ta` | `native_bool` | Treat the left matrix operand as transposed. † |
| `tb` | `native_bool` | Treat the right matrix operand as transposed. † |

```c
static void gemm ( const float * a , const float * b , float * c , int m , int n , int k , bool ta , bool tb )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`gemm`](../tensor.lm2#L1046):**

```lm2
tensor\utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1235)

Source: [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: gemm](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_adam`.

**Call shape [`ut_adam_alloc`](../tensor.lm2#L1469):**

```lm2
tensor\utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2879)

Source: [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)


<a id="method-capi_aa9ef598a469c5a3"></a>
## `ut_adam_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_adam` | Adam optimizer with parameters, gradient accumulators, first/second moments, learning settings, and step count. † |

```c
void ut_adam_free ( ut_adam * o )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_adam_free`](../tensor.lm2#L2223):**

```lm2
tensor\utensil\ut_adam_free(input_o)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2924)

Source: [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_adam_step`](../tensor.lm2#L1484):**

```lm2
tensor\utensil\ut_adam_step(input_o input_clip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2898)

Source: [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_adam_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_add`](../tensor.lm2#L2532):**

```lm2
tensor\utensil\ut_add(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1209)

Source: [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_add](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)


<a id="method-capi_59c8723362d40f5e"></a>
## `ut_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const_int_ptr` | Array of tensor dimension lengths. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_alloc ( int ndim , const int * dim , ut_dev dev )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_alloc`](../tensor.lm2#L1100):**

```lm2
tensor\utensil\ut_alloc(input_ndim input_dim input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-993)

Source: [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)


<a id="method-capi_34f7cef6fb928adb"></a>
## `ut_avgpool2d`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

(padding counts as zero, matching PyTorch's count_include_pad=True default)

**Native result:** `ut_tensor *`.

**Call shape [`ut_avgpool2d`](../tensor.lm2#L2034):**

```lm2
tensor\utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2691)

Source: [utensil.h:2689](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2689) · [utensil.h:2691](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_avgpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_avgpool2d_backward`](../tensor.lm2#L2106):**

```lm2
tensor\utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2713)

Source: [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_avgpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_batchnorm2d`.

**Call shape [`ut_batchnorm2d_alloc`](../tensor.lm2#L1259):**

```lm2
tensor\utensil\ut_batchnorm2d_alloc(input_c input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2373)

Source: [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_batchnorm2d_backward`](../tensor.lm2#L1506):**

```lm2
tensor\utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2497)

Source: [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497) · [utensil.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L112) · [utensil.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L103)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497)


<a id="method-capi_9e0f2c10238c9127"></a>
## `ut_batchnorm2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_batchnorm2d_cache` | Normalized channel values and reciprocal standard deviations retained for backpropagation. † |

```c
void ut_batchnorm2d_cache_free ( ut_batchnorm2d_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_batchnorm2d_cache_free`](../tensor.lm2#L2249):**

```lm2
tensor\utensil\ut_batchnorm2d_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2573)

Source: [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573) · [utensil.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L112)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573)


<a id="method-capi_1b32303707fde3df"></a>
## `ut_batchnorm2d_forward`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

stats and updates running_mean/running_var (EMA); training=false normalises with the running stats instead (eval/inference), matching nn.BatchNorm2d.

**Native result:** `ut_tensor *`.

**Call shape [`ut_batchnorm2d_forward`](../tensor.lm2#L1528):**

```lm2
tensor\utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2392)

Source: [utensil.h:2389](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2389) · [utensil.h:2392](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392) · [utensil.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L112) · [utensil.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L103)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392)


<a id="method-capi_92d0513e387a6138"></a>
## `ut_batchnorm2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Channel normalization parameters with gain, bias, running mean/variance, epsilon, and momentum. † |

```c
void ut_batchnorm2d_free ( ut_batchnorm2d * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_batchnorm2d_free`](../tensor.lm2#L2236):**

```lm2
tensor\utensil\ut_batchnorm2d_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2577)

Source: [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577) · [utensil.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L103)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_batchnorm2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_clone`](../tensor.lm2#L2627):**

```lm2
tensor\utensil\ut_clone(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1027)

Source: [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_clone](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_col2im`](../tensor.lm2#L2077):**

```lm2
tensor\utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1636)

Source: [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_col2im](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_conv1d`.

**Call shape [`ut_conv1d_alloc`](../tensor.lm2#L1179):**

```lm2
tensor\utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1676)

Source: [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv1d_backward`](../tensor.lm2#L1550):**

```lm2
tensor\utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1723)

Source: [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723) · [utensil.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L57) · [utensil.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L51)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723)


<a id="method-capi_0d8abb8b15a44573"></a>
## `ut_conv1d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_conv1d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

```c
void ut_conv1d_cache_free ( ut_conv1d_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv1d_cache_free`](../tensor.lm2#L2275):**

```lm2
tensor\utensil\ut_conv1d_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1768)

Source: [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768) · [utensil.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L57)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv1d_forward`](../tensor.lm2#L1568):**

```lm2
tensor\utensil\ut_conv1d_forward(input_l input_x input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1685)

Source: [utensil.h:1684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1684) · [utensil.h:1685](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685) · [utensil.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L57) · [utensil.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L51)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685)


<a id="method-capi_47ec9aefa7976e52"></a>
## `ut_conv1d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv1d` | One-dimensional convolution layer with kernel weights, bias, channel counts, stride, and padding. † |

```c
void ut_conv1d_free ( ut_conv1d * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv1d_free`](../tensor.lm2#L2262):**

```lm2
tensor\utensil\ut_conv1d_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1772)

Source: [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772) · [utensil.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L51)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv1d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_conv2d`.

**Call shape [`ut_conv2d_alloc`](../tensor.lm2#L1128):**

```lm2
tensor\utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2023)

Source: [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv2d_backward`](../tensor.lm2#L1590):**

```lm2
tensor\utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2110)

Source: [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110) · [utensil.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L88) · [utensil.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110)


<a id="method-capi_420418002bd240ae"></a>
## `ut_conv2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_conv2d_cache` | Retained input and column-expanded input used by convolution backpropagation. † |

```c
void ut_conv2d_cache_free ( ut_conv2d_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv2d_cache_free`](../tensor.lm2#L2301):**

```lm2
tensor\utensil\ut_conv2d_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2196)

Source: [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196) · [utensil.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L88)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_conv2d_forward`](../tensor.lm2#L1608):**

```lm2
tensor\utensil\ut_conv2d_forward(input_l input_x input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2033)

Source: [utensil.h:2032](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2032) · [utensil.h:2033](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033) · [utensil.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L88) · [utensil.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033)


<a id="method-capi_7ec4c9b337a87d2c"></a>
## `ut_conv2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_conv2d` | Two-dimensional convolution layer with kernel weights, bias, spatial sizes, stride, and padding. † |

```c
void ut_conv2d_free ( ut_conv2d * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_conv2d_free`](../tensor.lm2#L2288):**

```lm2
tensor\utensil\ut_conv2d_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2201)

Source: [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201) · [utensil.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L81)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_conv2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201)


<a id="method-capi_856e80e7a2f7330e"></a>
## `ut_cross_entropy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `logits` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `labels` | `const_int_ptr` | Integer target-class index for each item in the batch. † |
| `grad_in` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

**LMX result type:** `float`.

```c
float ut_cross_entropy ( ut_tensor * logits , const int * labels , ut_tensor * grad_in )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `float`.

**Call shape [`ut_cross_entropy`](../tensor.lm2#L1910):**

```lm2
tensor\utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2784)

Source: [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_cross_entropy](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_div`](../tensor.lm2#L2542):**

```lm2
tensor\utensil\ut_div(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1212)

Source: [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_div](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_dwconv2d`.

**Call shape [`ut_dwconv2d_alloc`](../tensor.lm2#L1154):**

```lm2
tensor\utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2213)

Source: [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_dwconv2d_backward`](../tensor.lm2#L1630):**

```lm2
tensor\utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2283)

Source: [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283) · [utensil.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L99) · [utensil.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L93)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283)


<a id="method-capi_cfc95059a5a34f0b"></a>
## `ut_dwconv2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_dwconv2d_cache` | Retained forward input used for depthwise-convolution gradients. † |

```c
void ut_dwconv2d_cache_free ( ut_dwconv2d_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_dwconv2d_cache_free`](../tensor.lm2#L2327):**

```lm2
tensor\utensil\ut_dwconv2d_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2361)

Source: [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361) · [utensil.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L99)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361)


<a id="method-capi_fcf75e38df77fecc"></a>
## `ut_dwconv2d_forward`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

filter (no cross-channel mixing) -- the depthwise half of a depthwise- separable conv; follow with a 1x1 ut_conv2d for the pointwise half.

**Native result:** `ut_tensor *`.

**Call shape [`ut_dwconv2d_forward`](../tensor.lm2#L1650):**

```lm2
tensor\utensil\ut_dwconv2d_forward(input_l input_x input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2224)

Source: [utensil.h:2221](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2221) · [utensil.h:2224](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224) · [utensil.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L99) · [utensil.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L93)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224)


<a id="method-capi_e9fd67eabb07f27e"></a>
## `ut_dwconv2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_dwconv2d` | Depthwise convolution layer with a separate spatial filter and bias per channel. † |

```c
void ut_dwconv2d_free ( ut_dwconv2d * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_dwconv2d_free`](../tensor.lm2#L2314):**

```lm2
tensor\utensil\ut_dwconv2d_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2365)

Source: [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365) · [utensil.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L93)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_dwconv2d_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_exp`](../tensor.lm2#L2454):**

```lm2
tensor\utensil\ut_exp(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1202)

Source: [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_exp](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)


<a id="method-capi_14e57780f153cdb9"></a>
## `ut_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_free ( ut_tensor * t )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_free`](../tensor.lm2#L2648):**

```lm2
tensor\utensil\ut_free(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1035)

Source: [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)


<a id="method-capi_9c43ada477b4cb96"></a>
## `ut_from_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const_int_ptr` | Array of tensor dimension lengths. † |
| `data` | `const_float_ptr` | Float values copied into the newly created tensor. † |
| `dev` | `ut_dev` | Execution/storage device: CPU or Metal GPU. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_from_data ( int ndim , const int * dim , const float * data , ut_dev dev )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_from_data`](../tensor.lm2#L1082):**

```lm2
tensor\utensil\ut_from_data(input_ndim input_dim input_data input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1020)

Source: [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_from_data](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)


<a id="method-capi_5c1951294be48454"></a>
## `ut_global_avgpool2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C], averaging each channel over H,W. No cache: backward |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_global_avgpool2d ( ut_tensor * x )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

========================================================= Pooling =========================================================

only needs H,W, which the caller already has from x's own shape.

**Native result:** `ut_tensor *`.

**Call shape [`ut_global_avgpool2d`](../tensor.lm2#L2681):**

```lm2
tensor\utensil\ut_global_avgpool2d(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2588)

Source: [utensil.h:2582](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2582) · [utensil.h:2588](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_global_avgpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_global_avgpool2d_backward`](../tensor.lm2#L1994):**

```lm2
tensor\utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2615)

Source: [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_global_avgpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_hardsigmoid`](../tensor.lm2#L2463):**

```lm2
tensor\utensil\ut_hardsigmoid(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1207)

Source: [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_hardsigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_hardswish`](../tensor.lm2#L2472):**

```lm2
tensor\utensil\ut_hardswish(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1208)

Source: [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_hardswish](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_im2col`](../tensor.lm2#L2047):**

```lm2
tensor\utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1598)

Source: [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_im2col](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)


<a id="method-capi_14388960473b2af6"></a>
## `ut_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `ut_shape` | Shape and strides used to convert multidimensional coordinates to a flat index. † |
| `idx` | `const_int_ptr` | Coordinate index for each tensor dimension. † |

**LMX result type:** `int`.

```c
int ut_index ( ut_shape s , const int * idx )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `int`.

**Call shape [`ut_index`](../tensor.lm2#L2201):**

```lm2
tensor\utensil\ut_index(input_s input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-938)

Source: [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_index](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_layernorm`.

**Call shape [`ut_layernorm_alloc`](../tensor.lm2#L1274):**

```lm2
tensor\utensil\ut_layernorm_alloc(input_d input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1430)

Source: [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_layernorm_backward`](../tensor.lm2#L1672):**

```lm2
tensor\utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1526)

Source: [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526) · [utensil.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L45) · [utensil.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526)


<a id="method-capi_458ae397d6beaa55"></a>
## `ut_layernorm_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_layernorm_cache` | Normalized values, means, and reciprocal standard deviations retained for backpropagation. † |

```c
void ut_layernorm_cache_free ( ut_layernorm_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_layernorm_cache_free`](../tensor.lm2#L2353):**

```lm2
tensor\utensil\ut_layernorm_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1585)

Source: [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585) · [utensil.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L45)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_layernorm_forward`](../tensor.lm2#L1690):**

```lm2
tensor\utensil\ut_layernorm_forward(input_l input_x input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1446)

Source: [utensil.h:1445](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1445) · [utensil.h:1446](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446) · [utensil.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L45) · [utensil.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446)


<a id="method-capi_57c2ad3a41a5a528"></a>
## `ut_layernorm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_layernorm` | Layer normalization parameters: gain, bias, normalized dimension length, and stabilizing epsilon. † |

```c
void ut_layernorm_free ( ut_layernorm * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_layernorm_free`](../tensor.lm2#L2340):**

```lm2
tensor\utensil\ut_layernorm_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1589)

Source: [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589) · [utensil.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L38)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_layernorm_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_linear`.

**Call shape [`ut_linear_alloc`](../tensor.lm2#L1199):**

```lm2
tensor\utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1330)

Source: [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_linear_backward`](../tensor.lm2#L1729):**

```lm2
tensor\utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1362)

Source: [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362) · [utensil.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362)


<a id="method-capi_8f9847aea7bbb0c2"></a>
## `ut_linear_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_linear` | Affine layer containing input/output dimensions, weights, and optional bias. † |
| `x` | `@ut_tensor` | [B,in], W:[in,out] → out:[B,out] |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_linear_forward ( ut_linear * l , ut_tensor * x )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

out = x @ W + bias

**Native result:** `ut_tensor *`.

**Call shape [`ut_linear_forward`](../tensor.lm2#L1707):**

```lm2
tensor\utensil\ut_linear_forward(input_l input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1339)

Source: [utensil.h:1337](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1337) · [utensil.h:1339](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339) · [utensil.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_forward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339)


<a id="method-capi_11f1a742d3eaf85c"></a>
## `ut_linear_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_linear` | Affine layer containing input/output dimensions, weights, and optional bias. † |

```c
void ut_linear_free ( ut_linear * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_linear_free`](../tensor.lm2#L2366):**

```lm2
tensor\utensil\ut_linear_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1385)

Source: [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385) · [utensil.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L32)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_linear_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385)


<a id="method-capi_59216c3c357f44e1"></a>
## `ut_lstm_alloc`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

========================================================= LSTM ========================================================= Vanilla single-layer LSTM. The two big matmuls per step (x@W_ih, h@W_hh) go through ut_matmul, so they run on whichever device the weights/inputs are on; the gating nonlinearities and state update are a plain CPU loop, the same way conv1d/conv2d finish their bias-add and layernorm/batchnorm2d compute their statistics. Stacking layers or running bidirectionally is left to the caller — wire two ut_lstm instances together.

**Native result:** `ut_lstm`.

**Call shape [`ut_lstm_alloc`](../tensor.lm2#L1221):**

```lm2
tensor\utensil\ut_lstm_alloc(input_in input_hidden input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1787)

Source: [utensil.h:1777](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1777) · [utensil.h:1787](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)


<a id="method-capi_86807652916e09e0"></a>
## `ut_lstm_backward`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

zeroed [B,hidden] tensor at the last step of a sequence). Accumulates into dW_ih/dW_hh/db (caller-owned accumulators, like every other _backward in this file); writes fresh *dx/*dh_prev/*dc_prev.

**Native result:** `void`.

**Call shape [`ut_lstm_backward`](../tensor.lm2#L1762):**

```lm2
tensor\utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1864)

Source: [utensil.h:1859](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1859) · [utensil.h:1864](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864) · [utensil.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L71) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864)


<a id="method-capi_a6c1bf189d0b1acc"></a>
## `ut_lstm_backward_seq`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

timestep (zero everywhere except where h_t is actually consumed — e.g. only the last slice populated for a many-to-one classifier that reads h_n). Accumulates into dW_ih/dW_hh/db; returns dx_seq [T,B,in].

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_backward_seq`](../tensor.lm2#L1788):**

```lm2
tensor\utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1985)

Source: [utensil.h:1981](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1981) · [utensil.h:1985](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985) · [utensil.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L76) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_backward_seq](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985)


<a id="method-capi_7bc12295fea6f554"></a>
## `ut_lstm_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_lstm_cache` | Per-step saved input, prior hidden/cell states, gate activations, and new cell state. † |

```c
void ut_lstm_cache_free ( ut_lstm_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_cache_free`](../tensor.lm2#L2392):**

```lm2
tensor\utensil\ut_lstm_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1931)

Source: [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931) · [utensil.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L71)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931)


<a id="method-capi_a4d096f293fd92fe"></a>
## `ut_lstm_forward_seq`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

cache may be NULL for an inference-only pass (no per-step gate state is kept, same as passing NULL to any other layer's _forward in this file). Returns h_seq [T,B,hidden]; writes the final state into *h_n/*c_n if given (both freshly owned tensors the caller must free).

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_forward_seq`](../tensor.lm2#L1843):**

```lm2
tensor\utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1946)

Source: [utensil.h:1941](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1941) · [utensil.h:1946](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946) · [utensil.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L76) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_forward_seq](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946)


<a id="method-capi_92ec5eff87bb8ad3"></a>
## `ut_lstm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@ut_lstm` | LSTM parameters containing input/recurrent gate weights, gate biases, and input/hidden dimensions. † |

```c
void ut_lstm_free ( ut_lstm * l )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_free`](../tensor.lm2#L2379):**

```lm2
tensor\utensil\ut_lstm_free(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1936)

Source: [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936)


<a id="method-capi_9825136145cf75b9"></a>
## `ut_lstm_seq_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_lstm_seq_cache` | Array of per-step LSTM caches and its time-step count. † |

```c
void ut_lstm_seq_cache_free ( ut_lstm_seq_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_lstm_seq_cache_free`](../tensor.lm2#L2405):**

```lm2
tensor\utensil\ut_lstm_seq_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2013)

Source: [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013) · [utensil.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L76)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_seq_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013)


<a id="method-capi_8122b140bc2822c5"></a>
## `ut_lstm_step`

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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

state into *c_out:[B,hidden] (required; caller owns the returned tensor and typically feeds it back in as c_prev on the next step).

**Native result:** `ut_tensor *`.

**Call shape [`ut_lstm_step`](../tensor.lm2#L1814):**

```lm2
tensor\utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1804)

Source: [utensil.h:1801](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1801) · [utensil.h:1804](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804) · [utensil.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L71) · [utensil.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_lstm_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_matmul`](../tensor.lm2#L2552):**

```lm2
tensor\utensil\ut_matmul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1250)

Source: [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_matmul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_matmul_t`](../tensor.lm2#L2170):**

```lm2
tensor\utensil\ut_matmul_t(input_a input_b input_ta input_tb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1301)

Source: [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_matmul_t](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_maxpool2d`](../tensor.lm2#L2130):**

```lm2
tensor\utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2643)

Source: [utensil.h:2642](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2642) · [utensil.h:2643](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643) · [utensil.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L117)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_maxpool2d_backward`](../tensor.lm2#L1859):**

```lm2
tensor\utensil\ut_maxpool2d_backward(input_cache input_grad_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2675)

Source: [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675) · [utensil.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L117)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675)


<a id="method-capi_2da7a865648580f4"></a>
## `ut_maxpool2d_cache_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@ut_maxpool2d_cache` | Selected maximum indices and original input dimensions used to route backward gradients. † |

```c
void ut_maxpool2d_cache_free ( ut_maxpool2d_cache * c )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_maxpool2d_cache_free`](../tensor.lm2#L2418):**

```lm2
tensor\utensil\ut_maxpool2d_cache_free(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2684)

Source: [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684) · [utensil.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/utensil/utensil.h#L117)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_maxpool2d_cache_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684)


<a id="method-capi_91e37f5c9f132766"></a>
## `ut_metal_ctx`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * ut_metal_ctx ( void )
```

**Native result:** `void *`.

**Call shape [`ut_metal_ctx`](../tensor.lm2#L2210):**

```lm2
tensor\utensil\ut_metal_ctx()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-887) · [utensil.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-904)

Source: [utensil.h:887](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_metal_ctx](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `float`.

**Call shape [`ut_mse`](../tensor.lm2#L2614):**

```lm2
tensor\utensil\ut_mse(input_pred input_target input_grad_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2808)

Source: [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_mse](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_mul`](../tensor.lm2#L2562):**

```lm2
tensor\utensil\ut_mul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1211)

Source: [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_mul](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_neg`](../tensor.lm2#L2481):**

```lm2
tensor\utensil\ut_neg(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1201)

Source: [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_neg](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_randn`](../tensor.lm2#L1243):**

```lm2
tensor\utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1007)

Source: [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_randn](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu`](../tensor.lm2#L2490):**

```lm2
tensor\utensil\ut_relu(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1205)

Source: [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu6`](../tensor.lm2#L2499):**

```lm2
tensor\utensil\ut_relu6(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1206)

Source: [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu6](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu6_backward`](../tensor.lm2#L2587):**

```lm2
tensor\utensil\ut_relu6_backward(input_grad_out input_fwd_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1409)

Source: [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu6_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_relu_backward`](../tensor.lm2#L2597):**

```lm2
tensor\utensil\ut_relu_backward(input_grad_out input_fwd_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1390)

Source: [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_relu_backward](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)


<a id="method-capi_37b2071d37fb5f49"></a>
## `ut_reshape`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `ndim` | `int` | Number of entries in `dims`. † |
| `dims` | `const_int_ptr` | New dimension lengths preserving the number of tensor elements. † |

```c
void ut_reshape ( ut_tensor * t , int ndim , const int * dims )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_reshape`](../tensor.lm2#L1976):**

```lm2
tensor\utensil\ut_reshape(input_t input_ndim input_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1067)

Source: [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_reshape](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_retain`](../tensor.lm2#L2636):**

```lm2
tensor\utensil\ut_retain(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1052)

Source: [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_retain](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_scale`](../tensor.lm2#L1926):**

```lm2
tensor\utensil\ut_scale(input_a input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1213)

Source: [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_scale](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_sgd`.

**Call shape [`ut_sgd_alloc`](../tensor.lm2#L1443):**

```lm2
tensor\utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2826)

Source: [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_alloc](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)


<a id="method-capi_3272f0466d3f1099"></a>
## `ut_sgd_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_sgd` | SGD optimizer with parameters, gradient accumulators, optional momentum buffers, and learning rate. † |

```c
void ut_sgd_free ( ut_sgd * o )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_free`](../tensor.lm2#L2431):**

```lm2
tensor\utensil\ut_sgd_free(input_o)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2869)

Source: [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_free](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_step`](../tensor.lm2#L1874):**

```lm2
tensor\utensil\ut_sgd_step(input_o input_clip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2849)

Source: [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_step](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)


<a id="method-capi_c623ee54b426341b"></a>
## `ut_sgd_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o` | `@ut_sgd` | SGD optimizer with parameters, gradient accumulators, optional momentum buffers, and learning rate. † |

```c
void ut_sgd_zero ( ut_sgd * o )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sgd_zero`](../tensor.lm2#L2440):**

```lm2
tensor\utensil\ut_sgd_zero(input_o)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2844)

Source: [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sgd_zero](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)


<a id="method-capi_dcdb4f3d7d3283e1"></a>
## `ut_shape_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const_int_ptr` | Array of tensor dimension lengths. † |

**LMX result type:** `ut_shape`.

```c
ut_shape ut_shape_new ( int ndim , const int * dim )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_shape`.

**Call shape [`ut_shape_new`](../tensor.lm2#L1062):**

```lm2
tensor\utensil\ut_shape_new(input_ndim input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-932)

Source: [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_shape_new](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_sigmoid`](../tensor.lm2#L2508):**

```lm2
tensor\utensil\ut_sigmoid(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1203)

Source: [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sigmoid](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_softmax`](../tensor.lm2#L1942):**

```lm2
tensor\utensil\ut_softmax(input_t input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-2739)

Source: [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_softmax](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_sub`](../tensor.lm2#L2572):**

```lm2
tensor\utensil\ut_sub(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1210)

Source: [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sub](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)


<a id="method-capi_16a0c5871a4194d9"></a>
## `ut_sync_cpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_sync_cpu ( ut_tensor * t )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sync_cpu`](../tensor.lm2#L2657):**

```lm2
tensor\utensil\ut_sync_cpu(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-944)

Source: [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sync_cpu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)


<a id="method-capi_f86d061c889c1f2e"></a>
## `ut_sync_gpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |

```c
void ut_sync_gpu ( ut_tensor * t )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_sync_gpu`](../tensor.lm2#L2666):**

```lm2
tensor\utensil\ut_sync_gpu(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-959)

Source: [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_sync_gpu](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_tanh`](../tensor.lm2#L2517):**

```lm2
tensor\utensil\ut_tanh(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1204)

Source: [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_tanh](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`ut_to_device`](../tensor.lm2#L2185):**

```lm2
tensor\utensil\ut_to_device(input_t input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-965)

Source: [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_to_device](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)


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

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_transpose`](../tensor.lm2#L2011):**

```lm2
tensor\utensil\ut_transpose(input_t input_dim0 input_dim1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1073)

Source: [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_transpose](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)


<a id="method-capi_28e70ff3070ea79c"></a>
## `ut_view`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@ut_tensor` | Tensor object describing an array of values and its dimensions. † |
| `ndim` | `int` | Number of entries in `dim`. † |
| `dim` | `const_int_ptr` | Array of tensor dimension lengths. † |

**LMX result type:** `@ut_tensor`.

```c
ut_tensor * ut_view ( ut_tensor * t , int ndim , const int * dim )
```

**Native build profile:**

- Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
- The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

**Native result:** `ut_tensor *`.

**Call shape [`ut_view`](../tensor.lm2#L1960):**

```lm2
tensor\utensil\ut_view(input_t input_ndim input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=en#line-1054)

Source: [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: utensil: ut_view](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)
