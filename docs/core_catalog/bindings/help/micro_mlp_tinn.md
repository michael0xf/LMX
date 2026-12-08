# micro_mlp:tinn — method reference

Pinned source version: `pinned snapshot 2020-11-27`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nips` | `int` | Number of input features. † |
| `nhid` | `int` | Number of neurons in the single hidden layer. † |
| `nops` | `int` | Number of output neurons. † |

**LMX result type:** `Tinn`.

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Native result:** `Tinn`.

**Call shape [`xtbuild`](../ml.lm2#L7720):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-112)

Source: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtbuild](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |

```c
void xtfree ( Tinn )
```

**Native result:** `void`.

**Call shape [`xtfree`](../ml.lm2#L7696):**

```lm2
ml\tinn\xtfree(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-161)

Source: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtfree](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `Tinn`.

```c
Tinn xtload ( const char * path )
```

**Native result:** `Tinn`.

**Call shape [`xtload`](../ml.lm2#L7706):**

```lm2
ml\tinn\xtload(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-143)

Source: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtload](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `in` | `const_float_ptr` | Input feature array for one sample. † |

**LMX result type:** `@float`.

```c
float * xtpredict ( Tinn , const float * in )
```

**Native result:** `float *`.

**Call shape [`xtpredict`](../ml.lm2#L7743):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-97)

Source: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtpredict](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const_float_ptr` | Float array whose entries are printed. † |
| `size` | `const_int` | Number of float entries to print. † |

```c
void xtprint ( const float * arr , const int size )
```

Prints an array of floats. Useful for printing predictions.

**Native result:** `void`.

**Call shape [`xtprint`](../ml.lm2#L7771):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-170)

Source: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtprint](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
void xtsave ( Tinn , const char * path )
```

**Native result:** `void`.

**Call shape [`xtsave`](../ml.lm2#L7731):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-131)

Source: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xtsave](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `in` | `const_float_ptr` | Input feature array for one sample. † |
| `tg` | `const_float_ptr` | Target output array used to compute training error. † |
| `rate` | `float` | Learning rate scaling the training weight update. † |

**LMX result type:** `float`.

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Native result:** `float`.

**Call shape [`xttrain`](../ml.lm2#L7759):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Tinn.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-104)

Source: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: tinn: xttrain](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)
