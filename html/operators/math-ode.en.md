# Differential equations

Solving ordinary differential equation systems — the liblsoda library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\ode`.

Prepare a context and options, set the initial `y` and `t`, then call `lsoda` for the requested time `tout`. The derivative method synchronously writes derivatives to the output array; the integrator retains state between calls.

Adaptive integration of ordinary differential equations with automatic selection between stiff and nonstiff methods.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liblsoda | [Help](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2) · [Example](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37215) | Adaptive integration of ordinary differential equations with automatic stiff/nonstiff method selection. |

## Contents

- [Problem creation and preparation](#purpose-setup)
- [Differential equation integration](#purpose-integration)
- [Resetting and resource release](#purpose-cleanup)

<a id="purpose-setup"></a>
## Problem creation and preparation

Create the context, configure its options and prepare the integration problem.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Context: `neq` gives equation count, `function` computes derivatives synchronously, `data` is its user data; `state = 1` starts a problem. |
| `opt` | Solver options: `rtol`/`atol` arrays of `neq` elements, task mode `itask`, step-size and step-count limits. |

- [`math\ode\lsoda_create_ctx`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_186995b9895bbc05)

  **Call form `lsoda_create_ctx`:** C99 f() does not establish the argument contract

  **C implementation:** [lsoda.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-883)

  Source: [lsoda.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-43) · [LMX description: science_extra_liblsoda.lmx:43](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_186995b9895bbc05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0)

  **Call form `lsoda_create_opt`:** C99 f() does not establish the argument contract

  **C implementation:** [lsoda.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-889)

  Source: [lsoda.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-44) · [LMX description: science_extra_liblsoda.lmx:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37247)

  prepares a lsoda_context_t with options. use lsoda_free on the context after the context is no longer used.

  **Call shape [`lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37247):**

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

  **C implementation:** [lsoda.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-436)

  Source: [lsoda.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-427) · [lsoda.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-37) · [LMX adapter: math.lm2:37237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37237)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_a540549d3eed5b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

<a id="purpose-integration"></a>
## Differential equation integration

Advance the solution of an ordinary differential equation system to a specified time.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Prepared context retained to continue integration. |
| `y` | Mutable array of `ctx.neq` values: initial state on input, solution on output. |
| `t`, `tout` | `t` is mutable current time, `tout` the target. Their units must match the callback’s independent variable. |

- [`math\ode\lsoda`](../../docs/core_catalog/bindings/math.lm2#L37232)

  integrate from t towards tout on context ctx.

  **Call shape [`lsoda`](../../docs/core_catalog/bindings/math.lm2#L37232):**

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

  **C implementation:** [lsoda.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-493)

  Source: [lsoda.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-490) · [lsoda.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-39) · [LMX adapter: math.lm2:37218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37218)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_beaed5e4b0c57a46).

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=en&ref=main#line-1)

<a id="example-capi_beaed5e4b0c57a46"></a>
### LMX example · `lsoda`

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

[`lsoda`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_beaed5e4b0c57a46) · [Reference inputs](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L68) · [Call check](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L96)

**Practical examples**

- [Integrating exponential decay](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#scenario-more_science_exponential_decay)

<a id="purpose-cleanup"></a>
## Resetting and resource release

Reset the integrator and release its context and options.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Context to reset or release internal work storage; the context block itself remains with the caller. |
| `opt` | Options block; `lsoda_free_opt` also frees its tolerance arrays. |

- [`math\ode\lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37259)

  destory a context, notice that the memory holding the context is not freed, since it may be an auto variable on the caller's stack.

  **Call shape [`lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37259):**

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

  **C implementation:** [lsoda.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-467)

  Source: [lsoda.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-463) · [lsoda.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-40) · [LMX adapter: math.lm2:37252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37252)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_fce998da4c5b1e9d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37276)

  **Call shape [`lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37276):**

  ```lm2
  math\ode\liblsoda\lsoda_free_opt(input_opt)
  ```

  **C implementation:** [lsoda.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-895)

  Source: [lsoda.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-41) · [LMX adapter: math.lm2:37271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37271)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_8a5ab182ea4a8ad6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37266)

  To reuse a context for a different problem (not continuing the current problem!), call lsoda_reset.

  **Call shape [`lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37266):**

  ```lm2
  math\ode\liblsoda\lsoda_reset(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All options are preserved, no new memory allocation is performed.
  this function merely resets all internal variables to their default value.

  </details>

  **C implementation:** [lsoda.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-457)

  Source: [lsoda.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=en#line-450) · [lsoda.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=en#line-38) · [LMX adapter: math.lm2:37252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-37252)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_d9932705793db47b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation) · [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

[All operator groups](../operators.en.md)
