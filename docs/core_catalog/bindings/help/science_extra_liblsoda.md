# science_extra:liblsoda — method reference

Pinned source version: `master snapshot retrieved 2026-11-25`. License: MIT.

<a id="example"></a>
## LMX example · `lsoda`

For exponential decay, the derivative is the negative of the current value. Call `lsoda_prepare` for one equation with derivative `−y`. Start with time 0 and value 1.

```lm2
ExponentialDecay:
    @math\ode\liblsoda\struct_lsoda_context_t: solver
    @double: value
    @double: time
    return: int
    run:
        double: finish := 1.0
        return: math\ode\liblsoda\lsoda(solver value time finish)
```

Status 2 means the solver reached time 1. The updated value is about 0.367879, as expected for exponential decay.

[`lsoda`](#method-capi_beaed5e4b0c57a46)

## Practical examples

- [Integrating exponential decay](#scenario-more_science_exponential_decay)

## Function examples

[`lsoda`](#worked-capi_beaed5e4b0c57a46) · [`lsoda_free`](#worked-capi_fce998da4c5b1e9d) · [`lsoda_prepare`](#worked-capi_a540549d3eed5b8a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_beaed5e4b0c57a46"></a>
## `lsoda`

integrate from t towards tout on context ctx.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | ODE solver context containing the derivative callback, equation count, user data and integration state. † |
| `y` | `@double` | State vector of neq dependent variables, supplied at the current time and updated by integration. † |
| `t` | `@double` | Current integration time on entry; receives the time reached by the solver. † |
| `tout` | `double` | Requested output time, interpreted according to the integration task mode. † |

**LMX result type:** `int`.

```c
int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )
```

**Native result:** `int`.

**Call shape [`lsoda`](../math.lm2#L37232):**

```lm2
math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
```

<a id="worked-capi_beaed5e4b0c57a46"></a>
**LMX example · `lsoda`**

Continue the same solver from time 1 to time 2.

```lm2
double: nextTime := 2.0
int: status := math\ode\liblsoda\lsoda(solver value time nextTime)
int: reached := status = 2
```

Check the status before reading the updated value. Status 2 makes the next sample available.

**C implementation:** [lsoda.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-493)

Source: [lsoda.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-490) · [lsoda.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-39) · [LMX adapter: math.lm2:37218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37218)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

<a id="scenario-more_science_exponential_decay"></a>
**Integrating exponential decay**

Solve y′=−y with initial condition y(0)=1 up to time 2. Give LSODA relative tolerance 10⁻⁹ and absolute tolerance 10⁻¹¹.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/science_extra_liblsoda.lm2"

ExponentialDecay:
    return: int
    run:
        math\ode\liblsoda\struct_lsoda_context_t: context
        math\ode\liblsoda\struct_lsoda_opt_t: options
        Standard\memset(@context 0 sizeof(context))
        Standard\memset(@options 0 sizeof(options))
        [1]double: rtol := [1e-9]
        [1]double: atol := [1e-11]
        [1]double: state := [1]
        double: time := 0
        context\function := LsodaNative\decayDerivative()
        context\neq := 1
        context\state := 1
        options\itask := 1
        options\rtol := @rtol[0]
        options\atol := @atol[0]
        Standard\assert(math\ode\lsoda_prepare(@context @options))
        Standard\assert(math\ode\lsoda(@context @state[0] @time 2) = 2)
        Standard\assert(context\state = 2 && time = 2)
        Standard\assert(math\fabs(state[0] - math\exp(-2.0)) < 2e-9)
        math\ode\lsoda_free(@context)
        Standard\puts("y(2) = exp(-2) within 2e-9")
        return: 0
```

The answer agrees with the exact exp(−2) within 2·10⁻⁹. Check successful completion and final time, then release the solver’s workspace.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=en&ref=main#line-1)


<a id="method-capi_186995b9895bbc05"></a>
## `lsoda_create_ctx`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@struct_lsoda_context_t`.

```c
struct lsoda_context_t * lsoda_create_ctx ( )
```

**Native result:** `struct lsoda_context_t *`.

**Call form `lsoda_create_ctx`:** C99 f() does not establish the argument contract

**C implementation:** [lsoda.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-883)

Source: [lsoda.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-43) · [LMX description: science_extra_liblsoda.lmx:43](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=en#line-43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_989a0dc62724e5e0"></a>
## `lsoda_create_opt`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@struct_lsoda_opt_t`.

```c
struct lsoda_opt_t * lsoda_create_opt ( )
```

**Native result:** `struct lsoda_opt_t *`.

**Call form `lsoda_create_opt`:** C99 f() does not establish the argument contract

**C implementation:** [lsoda.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-889)

Source: [lsoda.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-44) · [LMX description: science_extra_liblsoda.lmx:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=en#line-44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_fce998da4c5b1e9d"></a>
## `lsoda_free`

destory a context, notice that the memory holding the context is not freed, since it may be an auto variable on the caller's stack.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | ODE solver context containing the derivative callback, equation count, user data and integration state. † |

```c
void lsoda_free ( struct lsoda_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`lsoda_free`](../math.lm2#L37259):**

```lm2
math\ode\liblsoda\lsoda_free(input_ctx)
```

<a id="worked-capi_fce998da4c5b1e9d"></a>
**LMX example · `lsoda_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    math\ode\liblsoda\lsoda_free(ctx)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `lsoda_free`.

**C implementation:** [lsoda.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-467)

Source: [lsoda.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-463) · [lsoda.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-40) · [LMX adapter: math.lm2:37252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37252)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_8a5ab182ea4a8ad6"></a>
## `lsoda_free_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@struct_lsoda_opt_t` | Integration settings: relative/absolute tolerances, task mode, step limits and method-order limits. † |

```c
void lsoda_free_opt ( struct lsoda_opt_t * opt )
```

**Native result:** `void`.

**Call shape [`lsoda_free_opt`](../math.lm2#L37276):**

```lm2
math\ode\liblsoda\lsoda_free_opt(input_opt)
```

**C implementation:** [lsoda.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-895)

Source: [lsoda.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-41) · [LMX adapter: math.lm2:37271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37271)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_a540549d3eed5b8a"></a>
## `lsoda_prepare`

prepares a lsoda_context_t with options. use lsoda_free on the context after the context is no longer used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | ODE solver context containing the derivative callback, equation count, user data and integration state. † |
| `opt` | `@struct_lsoda_opt_t` | Integration settings: relative/absolute tolerances, task mode, step limits and method-order limits. † |

**LMX result type:** `int`.

```c
int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )
```

**Native result:** `int`.

**Call shape [`lsoda_prepare`](../math.lm2#L37247):**

```lm2
math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
```

<a id="worked-capi_a540549d3eed5b8a"></a>
**LMX example · `lsoda_prepare`**

Compare the result of `lsoda_prepare` with a reference value `expected` of the same type.

```lm2
int: observed := math\ode\liblsoda\lsoda_prepare(ctx opt)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

notice that a context can be reused to solve different problems,
in that case call lsoda_reset before starting to solve the new problem
with lsoda.

</details>

**C implementation:** [lsoda.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-436)

Source: [lsoda.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-427) · [lsoda.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-37) · [LMX adapter: math.lm2:37237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37237)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_d9932705793db47b"></a>
## `lsoda_reset`

To reuse a context for a different problem (not continuing the current problem!), call lsoda_reset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | ODE solver context containing the derivative callback, equation count, user data and integration state. † |

```c
void lsoda_reset ( struct lsoda_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`lsoda_reset`](../math.lm2#L37266):**

```lm2
math\ode\liblsoda\lsoda_reset(input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

All options are preserved, no new memory allocation is performed.
this function merely resets all internal variables to their default value.

</details>

**C implementation:** [lsoda.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-457)

Source: [lsoda.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-450) · [lsoda.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-38) · [LMX adapter: math.lm2:37252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37252)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)
