# base:sobol — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Native result:** `int`.

**LMX example:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Source-grounded example from the component help. Expected result: 11. Execution: NOT_RUN.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dim_num` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |
| `quasi` | `float [ ]` | Parameter of the source C declaration. |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i4_sobol(dim_num := input_dim_num; seed := input_seed; quasi := input_quasi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `skip` | `int` | Parameter of the source C declaration. |

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Native result:** `float *`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(m := input_m; n := input_n; skip := input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i4_uniform(b := input_b; c := input_c; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `long long int` | Parameter of the source C declaration. |

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `long long int` | Parameter of the source C declaration. |

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i1` | `long long int` | Parameter of the source C declaration. |
| `i2` | `long long int` | Parameter of the source C declaration. |

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_max(i1 := input_i1; i2 := input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i1` | `long long int` | Parameter of the source C declaration. |
| `i2` | `long long int` | Parameter of the source C declaration. |

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_min(i1 := input_i1; i2 := input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dim_num` | `int` | Parameter of the source C declaration. |
| `seed` | `long long int *` | Parameter of the source C declaration. |
| `quasi` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_sobol(dim_num := input_dim_num; seed := input_seed; quasi := input_quasi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `skip` | `int` | Parameter of the source C declaration. |

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Native result:** `double *`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(m := input_m; n := input_n; skip := input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `b` | `long long int` | Parameter of the source C declaration. |
| `c` | `long long int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Native result:** `long long int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_i8_uniform(b := input_b; c := input_c; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |

```c
int lmx_sobol_r4_nint ( float x )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_r4_nint(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `int *` | Parameter of the source C declaration. |

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Native result:** `float`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
int lmx_sobol_r8_nint ( double x )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_r8_nint(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output_filename` | `const char *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `table` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_r8mat_write(output_filename := input_output_filename; m := input_m; n := input_n; table := input_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dim_num` | `int` | Parameter of the source C declaration. |

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\sobol\lmx_sobol_tau_sobol(dim_num := input_dim_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
