# base:sobol — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the integer to be measured. N should be nonnegative. If N is nonpositive, I4_BIT_HI1 will always be 0. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Native result:** `int`.

**LMX example:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Source-grounded example from the component help. Expected result: 11. Execution: NOT_RUN.

**Call shape [`lmx_sobol_i4_bit_hi1`](../random.lm2#L3291):**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-36)

Source: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the integer to be measured. N should be nonnegative. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i4_bit_lo0`](../random.lm2#L3296):**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-105)

Source: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | Dimension of each point in the Sobol low-discrepancy sequence. † |
| `seed` | `@int` | Sequence index of the requested Sobol point, updated for the next call; this is not a random-generator seed. † |
| `quasi` | `float_array_parameter` | Output coordinates of the Sobol point, with dim_num components. † |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_i4_sobol`](../random.lm2#L3370):**

```lm2
random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28523)

Source: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of coordinates per generated Sobol point. † |
| `n` | `int` | Number of Sobol points to generate. † |
| `skip` | `int` | Number of initial Sobol points to skip before generating the batch. † |

**LMX result type:** `@float`.

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Native result:** `float *`.

**Call shape [`lmx_sobol_i4_sobol_generate`](../random.lm2#L3281):**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28537)

Source: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `int` | [in] the limits of the interval. (argument 1 of the source group `a, b`). |
| `c` | `int` | [in] the limits of the interval. (argument 2 of the source group `a, b`). |
| `seed` | `@int` | [in,out] the "seed" value, which should NOT be 0. On output, SEED has been updated. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i4_uniform`](../random.lm2#L3357):**

```lm2
random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:13893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13893)

Source: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944) · [sobol_c99.c:13946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13946)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `longlong` | Integer whose highest set bit or lowest clear bit is located. † |

**LMX result type:** `int`.

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i8_bit_hi1`](../random.lm2#L3323):**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:13991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13991)

Source: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `longlong` | Integer whose highest set bit or lowest clear bit is located. † |

**LMX result type:** `int`.

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i8_bit_lo0`](../random.lm2#L3328):**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:14060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-14060)

Source: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `longlong` | One of the two integers compared to select the maximum or minimum. † |
| `i2` | `longlong` | One of the two integers compared to select the maximum or minimum. † |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_max`](../random.lm2#L3308):**

```lm2
random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:27858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27858)

Source: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `longlong` | One of the two integers compared to select the maximum or minimum. † |
| `i2` | `longlong` | One of the two integers compared to select the maximum or minimum. † |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_min`](../random.lm2#L3314):**

```lm2
random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:27897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27897)

Source: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | Dimension of each point in the Sobol low-discrepancy sequence. † |
| `seed` | `@longlong` | Sequence index of the requested Sobol point, updated for the next call; this is not a random-generator seed. † |
| `quasi` | `double_array_parameter` | Output coordinates of the Sobol point, with dim_num components. † |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_i8_sobol`](../random.lm2#L3383):**

```lm2
random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28530)

Source: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of coordinates per generated Sobol point. † |
| `n` | `int` | Number of Sobol points to generate. † |
| `skip` | `int` | Number of initial Sobol points to skip before generating the batch. † |

**LMX result type:** `@double`.

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Native result:** `double *`.

**Call shape [`lmx_sobol_i8_sobol_generate`](../random.lm2#L3268):**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28546)

Source: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `longlong` | One endpoint of the inclusive interval for the generated pseudorandom integer; the implementation accepts either endpoint order. † |
| `c` | `longlong` | One endpoint of the inclusive interval for the generated pseudorandom integer; the implementation accepts either endpoint order. † |
| `seed` | `@int` | [in,out] the "seed" value, which should NOT be 0. On output, SEED has been updated. |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_uniform`](../random.lm2#L3397):**

```lm2
random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:27936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27936)

Source: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | [in] the value. |

**LMX result type:** `int`.

```c
int lmx_sobol_r4_nint ( float x )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_r4_nint`](../random.lm2#L3245):**

```lm2
random\sobol\lmx_sobol_r4_nint(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28034)

Source: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | [in,out] the "seed" value. Normally, this value should not be 0. On output, SEED has been updated. |

**LMX result type:** `float`.

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Native result:** `float`.

**Call shape [`lmx_sobol_r4_uniform_01`](../random.lm2#L3418):**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28089)

Source: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | [in] the value. |

**LMX result type:** `int`.

```c
int lmx_sobol_r8_nint ( double x )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_r8_nint`](../random.lm2#L3235):**

```lm2
random\sobol\lmx_sobol_r8_nint(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28190)

Source: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | [in,out] the "seed" value. Normally, this value should not be 0. On output, SEED has been updated. |

**LMX result type:** `double`.

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape [`lmx_sobol_r8_uniform_01`](../random.lm2#L3408):**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28245)

Source: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_filename` | `const_char_ptr` | [in] the output filename. |
| `m` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `table` | `double_array_parameter` | [in] the table data. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_r8mat_write`](../random.lm2#L3343):**

```lm2
random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28346)

Source: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374) · [sobol_c99.c:28376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28376) · [sobol_c99.c:28372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28372) · [sobol_c99.c:28378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28378)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the spatial dimension. Only values of 1 through 13 will result in useful responses. |

**LMX result type:** `int`.

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_tau_sobol`](../random.lm2#L3255):**

```lm2
random\sobol\lmx_sobol_tau_sobol(input_dim_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sobol_c99.c:28398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28398)

Source: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)
