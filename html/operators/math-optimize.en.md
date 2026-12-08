# Optimization

Optimization — the libLBFGS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\optimize`.

L-BFGS minimizes a multivariable function using its value and gradient. Supply an initial vector, parameters and a synchronous value-and-gradient method, then inspect the resulting vector and completion code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libLBFGS | [Help](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37659) | Minimize differentiable objectives through a synchronous value-and-gradient callback and optional progress callback. |

<a id="purpose-operations"></a>
## Minimization and optimization

| Arguments | Meaning and use |
| --- | --- |
| `n`, `x` | Dimension and mutable parameter vector: starting point on input, minimizer on output. |
| `proc_evaluate`, `instance` | Callback computes the objective and n-element gradient; `instance` passes problem data. |
| `proc_progress` | Optional progress callback called after iterations. |
| `param`, `ptr_fx` | Stopping/line-search parameters and final objective-value destination. |
| `err` | Completion code to obtain its textual description. |

- [`math\optimize\lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37755)

  Start a L-BFGS optimization.

  **Result:** int         The status code. This function returns zero if the
  minimization process terminates without an error. A
  non-zero value indicates an error.

  **Call shape [`lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37755):**

  ```lm2
  math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lbfgs.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-249)

  Source: [lbfgs.h:440](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L440) · [lbfgs.h:477](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_3269b6dba5e31cab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)

- [`math\optimize\lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37775)

  Free an array of variables.

  **Call shape [`lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37775):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_free(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lbfgs.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-239)

  Source: [lbfgs.h:510](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L510) · [lbfgs.h:516](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_1dc3cc24d811870c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_free](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)

- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37678)

  Allocate an array for variables.

  **Call shape [`lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37678):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_malloc(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lbfgs.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-227)

  Source: [lbfgs.h:497](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L497) · [lbfgs.h:508](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_8e3faacc08ad183c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_malloc](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)

- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37765)

  Initialize L-BFGS parameters to the default values.

  **Call shape [`lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37765):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lbfgs.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-244)

  Source: [lbfgs.h:487](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L487) · [lbfgs.h:495](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_e3835af35a545eca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_parameter_init](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)

- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37668)

  Get string description of an lbfgs() return code.

  **Call shape [`lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37668):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_strerror(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lbfgs.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-647)

  Source: [lbfgs.h:518](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L518) · [lbfgs.h:523](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_e8f10d24b8998dfb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [Repository: liblbfgs: lbfgs_strerror](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)

<a id="example-capi_3269b6dba5e31cab"></a>
### Call template: `math\optimize\lbfgs`

Recognize the zero vector as the minimizer of sum(x[i]*x[i]) and return LBFGS_ALREADY_MINIMIZED.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: n
        @math\optimize\liblbfgs\lbfgsfloatval_t: x
        @math\optimize\liblbfgs\lbfgsfloatval_t: ptr_fx
        math\optimize\liblbfgs\lbfgs_evaluate_t: proc_evaluate
        math\optimize\liblbfgs\lbfgs_progress_t: proc_progress
        @: instance
        @math\optimize\liblbfgs\lbfgs_parameter_t: param
        return: int
        run:
            return: math\optimize\lbfgs(n x ptr_fx proc_evaluate proc_progress instance param)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `n` | `16` — Number of variables, also compatible with the retained SSE alignment/count rules. |
| `x` | Sixteen zero lbfgsfloatval_t values allocated with lbfgs_malloc and kept suitably aligned. |
| `ptr_fx` | Writable lbfgsfloatval_t initialized to a sentinel. |
| `proc_evaluate` | Admitted synchronous callback returning sum(x[i]*x[i]) and writing g[i]=2*x[i] for all n entries; no asynchronous Message exchange is used to produce its return. |
| `proc_progress` | Admitted null progress callback; no progress notifications are requested. |
| `instance` | Admitted null user pointer; the stated objective needs no external state. |
| `param` | Live parameter struct initialized with lbfgs_parameter_init, leaving default epsilon and orthantwise_c=0. |

Conditions of this example:

- Use the actual configured lbfgsfloatval_t representation in all buffers and callbacks; release x with lbfgs_free.

The check expects the native result: `2`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe ptr_fx through a projection for configured lbfgsfloatval_t; the retained default is double. | `0.0` |

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L77) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L102)

Test execution status: `NOT_RUN`.
