# science_extra:liblsoda — method reference

Pinned source version: `master snapshot retrieved 2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_beaed5e4b0c57a46"></a>
## `lsoda`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |
| `y` | `@double` | — |
| `t` | `@double` | — |
| `tout` | `double` | — |

```c
int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )
```

integrate from t towards tout on context ctx.

**Native result:** `int`.

**Call shape [`lsoda`](../math.lm2#L34932):**

```lm2
math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lsoda.c:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L490) · [lsoda.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39)


<a id="method-capi_186995b9895bbc05"></a>
## `lsoda_create_ctx`

### Arguments

The C declaration does not specify an argument prototype.

```c
struct lsoda_context_t * lsoda_create_ctx ( )
```

**Native result:** `struct lsoda_context_t *`.

**Call form `lsoda_create_ctx`:** C99 f() does not establish the argument contract

Source: [lsoda.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_989a0dc62724e5e0"></a>
## `lsoda_create_opt`

### Arguments

The C declaration does not specify an argument prototype.

```c
struct lsoda_opt_t * lsoda_create_opt ( )
```

**Native result:** `struct lsoda_opt_t *`.

**Call form `lsoda_create_opt`:** C99 f() does not establish the argument contract

Source: [lsoda.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fce998da4c5b1e9d"></a>
## `lsoda_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |

```c
void lsoda_free ( struct lsoda_context_t * ctx )
```

destory a context, notice that the memory holding the context is not freed, since it may be an auto variable on the caller's stack.

**Native result:** `void`.

**Call shape [`lsoda_free`](../math.lm2#L34900):**

```lm2
math\ode\liblsoda\lsoda_free(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lsoda.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L463) · [lsoda.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40)


<a id="method-capi_8a5ab182ea4a8ad6"></a>
## `lsoda_free_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `c.lmx_science_extra_liblsoda_struct_lsoda_opt_t_8f30ed7455` | — |

```c
void lsoda_free_opt ( struct lsoda_opt_t * opt )
```

**Native result:** `void`.

**Call shape [`lsoda_free_opt`](../math.lm2#L34915):**

```lm2
math\ode\liblsoda\lsoda_free_opt(input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lsoda.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a540549d3eed5b8a"></a>
## `lsoda_prepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |
| `opt` | `c.lmx_science_extra_liblsoda_struct_lsoda_opt_t_8f30ed7455` | — |

```c
int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )
```

prepares a lsoda_context_t with options. use lsoda_free on the context after the context is no longer used.

notice that a context can be reused to solve different problems,
in that case call lsoda_reset before starting to solve the new problem
with lsoda.

**Native result:** `int`.

**Call shape [`lsoda_prepare`](../math.lm2#L34945):**

```lm2
math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lsoda.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L427) · [lsoda.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37)


<a id="method-capi_d9932705793db47b"></a>
## `lsoda_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |

```c
void lsoda_reset ( struct lsoda_context_t * ctx )
```

To reuse a context for a different problem (not continuing the current problem!), call lsoda_reset.

All options are preserved, no new memory allocation is performed.
this function merely resets all internal variables to their default value.

**Native result:** `void`.

**Call shape [`lsoda_reset`](../math.lm2#L34906):**

```lm2
math\ode\liblsoda\lsoda_reset(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lsoda.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L450) · [lsoda.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38)
