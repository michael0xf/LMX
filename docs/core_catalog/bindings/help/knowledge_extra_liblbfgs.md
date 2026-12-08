# knowledge_extra:liblbfgs — method reference

Pinned source version: `1.10.0 snapshot`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_3269b6dba5e31cab"></a>
## `lbfgs`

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

Start a L-BFGS optimization.

**Result:** int         The status code. This function returns zero if the
minimization process terminates without an error. A
non-zero value indicates an error.

**Call shape [`lbfgs`](../math.lm2#L37755):**

```lm2
math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lbfgs.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-249)

Source: [lbfgs.h:440](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L440) · [lbfgs.h:477](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)


<a id="method-capi_1dc3cc24d811870c"></a>
## `lbfgs_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@lbfgsfloatval_t` | The array of variables allocated by ::lbfgs_malloc function. |

```c
void lbfgs_free ( lbfgsfloatval_t * x )
```

Free an array of variables.

**Native result:** `void`.

**Call shape [`lbfgs_free`](../math.lm2#L37775):**

```lm2
math\optimize\liblbfgs\lbfgs_free(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lbfgs.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-239)

Source: [lbfgs.h:510](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L510) · [lbfgs.h:516](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_free](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)


<a id="method-capi_8e3faacc08ad183c"></a>
## `lbfgs_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | The number of variables. |

**LMX result type:** `@lbfgsfloatval_t`.

```c
lbfgsfloatval_t * lbfgs_malloc ( int n )
```

Allocate an array for variables.

This function allocates an array of variables for the convenience of
::lbfgs function; the function has a requreiemt for a variable array
when libLBFGS is built with SSE/SSE2 optimization routines. A user does
not have to use this function for libLBFGS built without SSE/SSE2
optimization.

**Native result:** `lbfgsfloatval_t *`.

**Call shape [`lbfgs_malloc`](../math.lm2#L37678):**

```lm2
math\optimize\liblbfgs\lbfgs_malloc(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lbfgs.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-227)

Source: [lbfgs.h:497](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L497) · [lbfgs.h:508](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_malloc](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)


<a id="method-capi_e3835af35a545eca"></a>
## `lbfgs_parameter_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `param` | `@lbfgs_parameter_t` | The pointer to the parameter structure. |

```c
void lbfgs_parameter_init ( lbfgs_parameter_t * param )
```

Initialize L-BFGS parameters to the default values.

Call this function to fill a parameter structure with the default values
and overwrite parameter values if necessary.

**Native result:** `void`.

**Call shape [`lbfgs_parameter_init`](../math.lm2#L37765):**

```lm2
math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lbfgs.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-244)

Source: [lbfgs.h:487](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L487) · [lbfgs.h:495](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_parameter_init](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)


<a id="method-capi_e8f10d24b8998dfb"></a>
## `lbfgs_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | A value returned by lbfgs(). |

**LMX result type:** `const_char_ptr`.

```c
const char * lbfgs_strerror ( int err )
```

Get string description of an lbfgs() return code.

**Native result:** `const char *`.

**Call shape [`lbfgs_strerror`](../math.lm2#L37668):**

```lm2
math\optimize\liblbfgs\lbfgs_strerror(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lbfgs.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-647)

Source: [lbfgs.h:518](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L518) · [lbfgs.h:523](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_strerror](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)
