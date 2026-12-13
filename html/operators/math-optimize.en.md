# Optimization

Optimization — the libLBFGS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\optimize`.

L-BFGS minimizes a multivariable function using its value and gradient. Supply an initial vector, parameters and a synchronous value-and-gradient method, then inspect the resulting vector and completion code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libLBFGS | [Help](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37314) | Minimize differentiable objectives through a synchronous value-and-gradient callback and optional progress callback. |

<a id="purpose-operations"></a>
## Minimization and optimization

| Arguments | Meaning and use |
| --- | --- |
| `n`, `x` | Dimension and mutable parameter vector: starting point on input, minimizer on output. |
| `proc_evaluate`, `instance` | Callback computes the objective and n-element gradient; `instance` passes problem data. |
| `proc_progress` | Optional progress callback called after iterations. |
| `param`, `ptr_fx` | Stopping/line-search parameters and final objective-value destination. |
| `err` | Completion code to obtain its textual description. |

- [`math\optimize\lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37410)

  Start a L-BFGS optimization.

  **Result:** int         The status code. This function returns zero if the
  minimization process terminates without an error. A
  non-zero value indicates an error.

  **Call shape [`lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37410):**

  ```lm2
  math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
  ```

  **C implementation:** [lbfgs.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-249)

  Source: [lbfgs.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-440) · [LMX adapter: math.lm2:37378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378) · [lbfgs.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-477) · [LMX adapter: math.lm2:37378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_3269b6dba5e31cab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:477 (liblbfgs: lbfgs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-477) · [LMX adapter: math.lm2:37378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37378)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.lm3&lang=en&ref=main#line-1)

- [`math\optimize\lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37430)

  Free an array of variables.

  **Call shape [`lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37430):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_free(input_x)
  ```

  **C implementation:** [lbfgs.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-239)

  Source: [lbfgs.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-510) · [LMX adapter: math.lm2:37425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425) · [lbfgs.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-516) · [LMX adapter: math.lm2:37425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_1dc3cc24d811870c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:516 (liblbfgs: lbfgs_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-516) · [LMX adapter: math.lm2:37425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37425)

- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37333)

  Allocate an array for variables.

  **Call shape [`lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37333):**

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

  **C implementation:** [lbfgs.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-227)

  Source: [lbfgs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-497) · [LMX adapter: math.lm2:37327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327) · [lbfgs.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-508) · [LMX adapter: math.lm2:37327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_8e3faacc08ad183c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:508 (liblbfgs: lbfgs_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-508) · [LMX adapter: math.lm2:37327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37327)

- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37420)

  Initialize L-BFGS parameters to the default values.

  **Call shape [`lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37420):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function to fill a parameter structure with the default values
  and overwrite parameter values if necessary.

  </details>

  **C implementation:** [lbfgs.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-244)

  Source: [lbfgs.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-487) · [LMX adapter: math.lm2:37415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415) · [lbfgs.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-495) · [LMX adapter: math.lm2:37415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_e3835af35a545eca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:495 (liblbfgs: lbfgs_parameter_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-495) · [LMX adapter: math.lm2:37415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37415)

- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37323)

  Get string description of an lbfgs() return code.

  **Call shape [`lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37323):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_strerror(input_err)
  ```

  **C implementation:** [lbfgs.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=en#line-647)

  Source: [lbfgs.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-518) · [LMX adapter: math.lm2:37317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317) · [lbfgs.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-523) · [LMX adapter: math.lm2:37317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_e8f10d24b8998dfb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Limited-memory BFGS](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Wikipedia: Mathematical optimization](https://en.wikipedia.org/wiki/Mathematical_optimization) · [C source: lbfgs.h:523 (liblbfgs: lbfgs_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=en#line-523) · [LMX adapter: math.lm2:37317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37317)

<a id="example-capi_3269b6dba5e31cab"></a>
### LMX example · `lbfgs`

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

[`lbfgs`](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#method-capi_3269b6dba5e31cab) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L77) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L102)

**Practical examples**

- [Minimizing a quadratic function](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#scenario-more_science_quadratic_minimum)
