# knowledge_extra:liblbfgs — method reference

Pinned source version: `1.10.0 snapshot`. License: MIT.

<a id="example"></a>
## LMX example · `lbfgs`

Minimize the sum of 16 squares. Start at a zero vector from `lbfgs_malloc`. The `evaluate` callback returns the sum and writes twice each coordinate as the gradient. Supply a result slot and default options, leaving progress and context null.

```lm2
AtMinimum:
    @math\optimize\liblbfgs\lbfgsfloatval_t: point
    @math\optimize\liblbfgs\lbfgsfloatval_t: value
    math\optimize\liblbfgs\lbfgs_evaluate_t: evaluate
    math\optimize\liblbfgs\lbfgs_progress_t: progress
    @: context
    @math\optimize\liblbfgs\lbfgs_parameter_t: options
    return: int
    run:
        int: count := 16
        return: math\optimize\liblbfgs\lbfgs(count point value evaluate progress context options)
```

Code 2 means the initial point is already a minimum. The sum is zero. Release the vector with `lbfgs_free`.

[`lbfgs`](#method-capi_3269b6dba5e31cab)

## Practical examples

- [Minimizing a quadratic function](#scenario-more_science_quadratic_minimum)

## Function examples

[`lbfgs_malloc`](#worked-capi_8e3faacc08ad183c)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_3269b6dba5e31cab"></a>
## `lbfgs`

Start a L-BFGS optimization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | The number of variables. |
| `x` | `@lbfgsfloatval_t` | The array of variables. A client program can set default values for the optimization and receive the optimization result through this array. This array must be allocated by ::lbfgs_malloc function for libLBFGS built with SSE/SSE2 optimization routine enabled. The library built without SSE/SSE2 optimization does not have such a requirement. |
| `ptr_fx` | `@lbfgsfloatval_t` | The pointer to the variable that receives the final value of the objective function for the variables. This argument can be set to `NULL` if the final value of the objective function is unnecessary. |
| `proc_evaluate` | `lbfgs_evaluate_t` | The callback function to provide function and gradient evaluations given a current values of variables. A client program must implement a callback function compatible with \ref lbfgs_evaluate_t and pass the pointer to the callback function. |
| `proc_progress` | `lbfgs_progress_t` | The callback function to receive the progress (the number of iterations, the current value of the objective function) of the minimization process. This argument can be set to `NULL` if a progress report is unnecessary. |
| `instance` | `@` | A user data for the client program. The callback functions will receive the value of this argument. |
| `param` | `@lbfgs_parameter_t` | The pointer to a structure representing parameters for L-BFGS optimization. A client program can set this parameter to `NULL` to use the default parameters. Call lbfgs_parameter_init() function to fill a structure with the default values. |

**LMX result type:** `int`.

```c
int lbfgs ( int n , lbfgsfloatval_t * x , lbfgsfloatval_t * ptr_fx , lbfgs_evaluate_t proc_evaluate , lbfgs_progress_t proc_progress , void * instance , lbfgs_parameter_t * param )
```

**Result:** int         The status code. This function returns zero if the
minimization process terminates without an error. A
non-zero value indicates an error.

**Call shape [`lbfgs`](../math.lm2#L37410):**

```lm2
math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
```

**C implementation:** [lbfgs.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-249)

Source: [lbfgs.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-440) · [LMX adapter: math.lm2:37378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378) · [lbfgs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-477) · [LMX adapter: math.lm2:37378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:477 (liblbfgs: lbfgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-477) · [LMX adapter: math.lm2:37378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378)

<a id="scenario-more_science_quadratic_minimum"></a>
**Minimizing a quadratic function**

Minimize (x−3)²+(y+2)² from (0,0). The callback returns the objective and its gradient, the rate of change along each coordinate.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_liblbfgs.lm2"

QuadraticMinimum:
    return: int
    run:
        @math\optimize\liblbfgs\lbfgsfloatval_t: x := math\optimize\lbfgs_malloc(2)
        math\optimize\liblbfgs\lbfgsfloatval_t: value
        Standard\assert(x != 0)
        x[0] := 0
        x[1] := 0
        math\optimize\liblbfgs\lbfgs_parameter_t: parameters
        math\optimize\lbfgs_parameter_init(@parameters)
        int: status := math\optimize\lbfgs(2 x @value LbfgsNative\quadraticObjective() 0 0 @parameters)
        Standard\assert(status = LbfgsNative\success())
        Standard\assert(math\fabs(x[0] - 3) < 1e-6 && math\fabs(x[1] + 2) < 1e-6)
        Standard\assert(value < 1e-12)
        math\optimize\lbfgs_free(x)
        Standard\puts("minimum = (3, -2); objective < 1e-12")
        return: 0
```

L-BFGS finds (3,−2) within 10⁻⁶, with objective below 10⁻¹². Free the vector allocated by the library.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1dc3cc24d811870c"></a>
## `lbfgs_free`

Free an array of variables.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@lbfgsfloatval_t` | The array of variables allocated by ::lbfgs_malloc function. |

```c
void lbfgs_free ( lbfgsfloatval_t * x )
```

**Native result:** `void`.

**Call shape [`lbfgs_free`](../math.lm2#L37430):**

```lm2
math\optimize\liblbfgs\lbfgs_free(input_x)
```

**C implementation:** [lbfgs.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-239)

Source: [lbfgs.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-510) · [LMX adapter: math.lm2:37425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425) · [lbfgs.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-516) · [LMX adapter: math.lm2:37425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:516 (liblbfgs: lbfgs_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-516) · [LMX adapter: math.lm2:37425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425)


<a id="method-capi_8e3faacc08ad183c"></a>
## `lbfgs_malloc`

Allocate an array for variables.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | The number of variables. |

**LMX result type:** `@lbfgsfloatval_t`.

```c
lbfgsfloatval_t * lbfgs_malloc ( int n )
```

**Native result:** `lbfgsfloatval_t *`.

**Call shape [`lbfgs_malloc`](../math.lm2#L37333):**

```lm2
math\optimize\liblbfgs\lbfgs_malloc(input_n)
```

<a id="worked-capi_8e3faacc08ad183c"></a>
**LMX example · `lbfgs_malloc`**

Save the address returned by `lbfgs_malloc` and check it before accessing the data.

```lm2
@math\optimize\liblbfgs\lbfgsfloatval_t: address := math\optimize\liblbfgs\lbfgs_malloc(n)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

This function allocates an array of variables for the convenience of
::lbfgs function; the function has a requreiemt for a variable array
when libLBFGS is built with SSE/SSE2 optimization routines. A user does
not have to use this function for libLBFGS built without SSE/SSE2
optimization.

</details>

**C implementation:** [lbfgs.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-227)

Source: [lbfgs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-497) · [LMX adapter: math.lm2:37327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327) · [lbfgs.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-508) · [LMX adapter: math.lm2:37327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:508 (liblbfgs: lbfgs_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-508) · [LMX adapter: math.lm2:37327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327)


<a id="method-capi_e3835af35a545eca"></a>
## `lbfgs_parameter_init`

Initialize L-BFGS parameters to the default values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `param` | `@lbfgs_parameter_t` | The pointer to the parameter structure. |

```c
void lbfgs_parameter_init ( lbfgs_parameter_t * param )
```

**Native result:** `void`.

**Call shape [`lbfgs_parameter_init`](../math.lm2#L37420):**

```lm2
math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
```

<details>
<summary>Details from the library documentation</summary>

Call this function to fill a parameter structure with the default values
and overwrite parameter values if necessary.

</details>

**C implementation:** [lbfgs.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-244)

Source: [lbfgs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-487) · [LMX adapter: math.lm2:37415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415) · [lbfgs.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-495) · [LMX adapter: math.lm2:37415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:495 (liblbfgs: lbfgs_parameter_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-495) · [LMX adapter: math.lm2:37415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415)


<a id="method-capi_e8f10d24b8998dfb"></a>
## `lbfgs_strerror`

Get string description of an lbfgs() return code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | A value returned by lbfgs(). |

**LMX result type:** `const: @char`.

```c
const char * lbfgs_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape [`lbfgs_strerror`](../math.lm2#L37323):**

```lm2
math\optimize\liblbfgs\lbfgs_strerror(input_err)
```

**C implementation:** [lbfgs.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-647)

Source: [lbfgs.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-518) · [LMX adapter: math.lm2:37317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317) · [lbfgs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-523) · [LMX adapter: math.lm2:37317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:523 (liblbfgs: lbfgs_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-523) · [LMX adapter: math.lm2:37317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317)
