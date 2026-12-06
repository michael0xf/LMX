# base:sparse_grid_hw — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f328afa80aba66f"></a>
## `lmx_sparse_cce_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_cce_order ( int l )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
```

Source-grounded example from the component help. Expected result: 5. Execution: NOT_RUN.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bb0caf1568caef1"></a>
## `lmx_sparse_ccl_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_ccl_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a03526b6db4d8f63"></a>
## `lmx_sparse_ccs_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_ccs_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9a08dbbd164a0cd"></a>
## `lmx_sparse_fn_integral`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |

```c
double lmx_sparse_fn_integral ( int d )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(d := input_d; n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5494d257c69f42e"></a>
## `lmx_sparse_fu_integral`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |

```c
double lmx_sparse_fu_integral ( int d )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(d := input_d; n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_825e28996303e99b"></a>
## `lmx_sparse_get_seq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |
| `norm` | `int` | Parameter of the source C declaration. |
| `seq_num` | `int` | Parameter of the source C declaration. |

```c
int * lmx_sparse_get_seq ( int d , int norm , int seq_num )
```

**Native result:** `int *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(d := input_d; norm := input_norm; seq_num := input_seq_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae2124eb7d074bc9"></a>
## `lmx_sparse_gqn2_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_gqn2_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f71b55cd3e6f56bf"></a>
## `lmx_sparse_gqn_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_gqn_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bdbbee1ccb7cb112"></a>
## `lmx_sparse_gqu_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_gqu_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32d2ef686613e5ab"></a>
## `lmx_sparse_i4_choose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_choose ( int n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a4ebd4d5476d844"></a>
## `lmx_sparse_i4_factorial2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_factorial2 ( int n )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1098ad99975f5bd"></a>
## `lmx_sparse_i4_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i1` | `int` | Parameter of the source C declaration. |
| `i2` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_max ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(i1 := input_i1; i2 := input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35f0ec3f3cabee4a"></a>
## `lmx_sparse_i4_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i1` | `int` | Parameter of the source C declaration. |
| `i2` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_min ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(i1 := input_i1; i2 := input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af88064caed3e68e"></a>
## `lmx_sparse_i4_mop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_mop ( int i )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2d8ab7c06fde24b"></a>
## `lmx_sparse_i4_power`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i` | `int` | Parameter of the source C declaration. |
| `j` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4_power ( int i , int j )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(i := input_i; j := input_j)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(m := input_m; n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |
| `ilo` | `int` | Parameter of the source C declaration. |
| `jlo` | `int` | Parameter of the source C declaration. |
| `ihi` | `int` | Parameter of the source C declaration. |
| `jhi` | `int` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Native result:** `int *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `int [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f756b6934fee4c63"></a>
## `lmx_sparse_kpn_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_kpn_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36c3d264245cd136"></a>
## `lmx_sparse_kpu_order`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_kpu_order ( int l )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_131b799265049547"></a>
## `lmx_sparse_num_seq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_num_seq ( int n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ef60fba332a9c76"></a>
## `lmx_sparse_nwspgr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rule` | `void ( int n , double x [ ] , double w [ ] )` | Parameter of the source C declaration. |
| `rule_order` | `int ( int l )` | Parameter of the source C declaration. |
| `dim` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |
| `r_size` | `int` | Parameter of the source C declaration. |
| `s_size` | `int *` | Parameter of the source C declaration. |
| `nodes` | `double [ ]` | Parameter of the source C declaration. |
| `weights` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(rule := input_rule; rule_order := input_rule_order; dim := input_dim; k := input_k; r_size := input_r_size; s_size := input_s_size; nodes := input_nodes; weights := input_weights)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40334215c1498655"></a>
## `lmx_sparse_nwspgr_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rule_order` | `int ( int l )` | Parameter of the source C declaration. |
| `dim` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int lmx_sparse_nwspgr_size ( int rule_order ( int l ) , int dim , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order := input_rule_order; dim := input_dim; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(m := input_m; n := input_n; x := input_x; w := input_w; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfc10c309502fbe4"></a>
## `lmx_sparse_r8_uniform_01`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double lmx_sparse_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `nr` | `int [ ]` | Parameter of the source C declaration. |

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Native result:** `int *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(m := input_m; nr := input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mn` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `roff` | `int [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(mn := input_mn; a := input_a; m := input_m; roff := input_roff; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mn` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `roff` | `int [ ]` | Parameter of the source C declaration. |
| `i` | `int` | Parameter of the source C declaration. |

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mn` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `roff` | `int [ ]` | Parameter of the source C declaration. |
| `i` | `int` | Parameter of the source C declaration. |
| `ai` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i; ai := input_ai)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d69cc6c96f475a19"></a>
## `lmx_sparse_r8mat_normal_01_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double * lmx_sparse_r8mat_normal_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(m := input_m; n := input_n; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(m := input_m; n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `ilo` | `int` | Parameter of the source C declaration. |
| `jlo` | `int` | Parameter of the source C declaration. |
| `ihi` | `int` | Parameter of the source C declaration. |
| `jhi` | `int` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79507666fe5f37b4"></a>
## `lmx_sparse_r8mat_uniform_01_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double * lmx_sparse_r8mat_uniform_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(m := input_m; n := input_n; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a1` | `double [ ]` | Parameter of the source C declaration. |
| `a2` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(n := input_n; a1 := input_a1; a2 := input_a2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `factor_index` | `int` | Parameter of the source C declaration. |
| `factor_order` | `int` | Parameter of the source C declaration. |
| `factor_value` | `double [ ]` | Parameter of the source C declaration. |
| `factor_num` | `int` | Parameter of the source C declaration. |
| `point_num` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `factor_index` | `int` | Parameter of the source C declaration. |
| `factor_order` | `int` | Parameter of the source C declaration. |
| `factor_value` | `double [ ]` | Parameter of the source C declaration. |
| `factor_num` | `int` | Parameter of the source C declaration. |
| `point_num` | `int` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a1` | `double [ ]` | Parameter of the source C declaration. |
| `a2` | `double [ ]` | Parameter of the source C declaration. |

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(n := input_n; a1 := input_a1; a2 := input_a2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df9e8b5ad8dfe5d4"></a>
## `lmx_sparse_r8vec_normal_01_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double * lmx_sparse_r8vec_normal_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(n := input_n; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(n := input_n; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double [ ]` | Parameter of the source C declaration. |
| `title` | `char *` | Parameter of the source C declaration. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(n := input_n; a := input_a; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b451e74d53563739"></a>
## `lmx_sparse_r8vec_uniform_01_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `seed` | `int *` | Parameter of the source C declaration. |

```c
double * lmx_sparse_r8vec_uniform_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(n := input_n; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9402640310133f9"></a>
## `lmx_sparse_rule_adjust`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `d` | `double` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(a := input_a; b := input_b; c := input_c; d := input_d; n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double [ ]` | Parameter of the source C declaration. |
| `w` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(m := input_m; n := input_n; x := input_x; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e76b0db8c0f4d12"></a>
## `lmx_sparse_sort_heap_external`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `indx` | `int *` | Parameter of the source C declaration. |
| `i` | `int *` | Parameter of the source C declaration. |
| `j` | `int *` | Parameter of the source C declaration. |
| `isgn` | `int` | Parameter of the source C declaration. |

```c
void lmx_sparse_sort_heap_external ( int n , int * indx , int * i , int * j , int isgn )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(n := input_n; indx := input_indx; i := input_i; j := input_j; isgn := input_isgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nr` | `int` | Parameter of the source C declaration. |
| `dim` | `int` | Parameter of the source C declaration. |
| `nodes` | `double [ ]` | Parameter of the source C declaration. |
| `x0` | `double` | Parameter of the source C declaration. |

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(nr := input_nr; dim := input_dim; nodes := input_nodes; x0 := input_x0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |
| `order1d` | `int [ ]` | Parameter of the source C declaration. |
| `n1d` | `int` | Parameter of the source C declaration. |
| `x1d` | `double [ ]` | Parameter of the source C declaration. |
| `w1d` | `double [ ]` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `xnd` | `double [ ]` | Parameter of the source C declaration. |
| `wnd` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(d := input_d; order1d := input_order1d; n1d := input_n1d; x1d := input_x1d; w1d := input_w1d; n := input_n; xnd := input_xnd; wnd := input_wnd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nc` | `int` | Parameter of the source C declaration. |
| `xc` | `double [ ]` | Parameter of the source C declaration. |
| `wc` | `double [ ]` | Parameter of the source C declaration. |
| `dim` | `int` | Parameter of the source C declaration. |
| `nr` | `int [ ]` | Parameter of the source C declaration. |
| `roff` | `int [ ]` | Parameter of the source C declaration. |
| `np` | `int` | Parameter of the source C declaration. |
| `xp` | `double [ ]` | Parameter of the source C declaration. |
| `wp` | `double [ ]` | Parameter of the source C declaration. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(nc := input_nc; xc := input_xc; wc := input_wc; dim := input_dim; nr := input_nr; roff := input_roff; np := input_np; xp := input_xp; wp := input_wp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
