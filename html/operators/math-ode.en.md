# Differential equations

Solving ordinary differential equation systems — the liblsoda library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\ode`.

Prepare a context and options, set the initial `y` and `t`, then call `lsoda` for the requested time `tout`. The derivative method synchronously writes derivatives to the output array; the integrator retains state between calls.

Adaptive integration of ordinary differential equations with automatic selection between stiff and nonstiff methods.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liblsoda | [Help](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L34891) | Adaptive integration of ordinary differential equations with automatic stiff/nonstiff method selection. |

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

  Source: [lsoda.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_186995b9895bbc05).

- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0)

  **Call form `lsoda_create_opt`:** C99 f() does not establish the argument contract

  Source: [lsoda.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0).

- [`math\ode\lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L34945)

  prepares a lsoda_context_t with options. use lsoda_free on the context after the context is no longer used.

  **Call shape [`lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L34945):**

  ```lm2
  math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lsoda.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L427) · [lsoda.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_a540549d3eed5b8a).

<a id="purpose-integration"></a>
## Differential equation integration

Advance the solution of an ordinary differential equation system to a specified time.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Prepared context retained to continue integration. |
| `y` | Mutable array of `ctx.neq` values: initial state on input, solution on output. |
| `t`, `tout` | `t` is mutable current time, `tout` the target. Their units must match the callback’s independent variable. |

- [`math\ode\lsoda`](../../docs/core_catalog/bindings/math.lm2#L34932)

  integrate from t towards tout on context ctx.

  **Call shape [`lsoda`](../../docs/core_catalog/bindings/math.lm2#L34932):**

  ```lm2
  math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lsoda.c:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L490) · [lsoda.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_beaed5e4b0c57a46).

<a id="example-capi_beaed5e4b0c57a46"></a>
### Call template: `math\ode\lsoda`

Integrate y'=-y from y(0)=1 to t=1 with one equation; check the native completion state 2.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b: ctx
        @double: y
        @double: t
        double: tout
        return: int
        run:
            return: math\ode\lsoda(ctx y t tout)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ctx` | A prepared lsoda_context_t with neq=1, state=1, synchronous derivative callback ydot[0]=-y[0], and a successfully prepared option block. |
| `y` | A writable one-double array initially containing 1.0. |
| `t` | A writable native double initially containing 0.0. |
| `tout` | `1.0` — Requested endpoint. |

Conditions of this example:

- Set itask=1, rtol[0]=1e-9 and atol[0]=1e-12 in live arrays; zero-initialize remaining option fields and check lsoda_prepare.
- The derivative callback writes its output and returns during the C call; it cannot depend on an asynchronous Message result.
- The fixture keeps the context, callback, option block and arrays live, then calls lsoda_free. The callback receives borrowed y and ydot arrays.

The check expects the native result: `2`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Integrated solution e^(-1). | `0.36787944117144233 ± 0.00000001` |
| Requested output time. | `1.0` |

[LMX example](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L67) · [LMX test](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L95)

Test execution status: `NOT_RUN`.

<a id="purpose-cleanup"></a>
## Resetting and resource release

Reset the integrator and release its context and options.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Context to reset or release internal work storage; the context block itself remains with the caller. |
| `opt` | Options block; `lsoda_free_opt` also frees its tolerance arrays. |

- [`math\ode\lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L34900)

  destory a context, notice that the memory holding the context is not freed, since it may be an auto variable on the caller's stack.

  **Call shape [`lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L34900):**

  ```lm2
  math\ode\liblsoda\lsoda_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lsoda.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L463) · [lsoda.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_fce998da4c5b1e9d).

- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L34915)

  **Call shape [`lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L34915):**

  ```lm2
  math\ode\liblsoda\lsoda_free_opt(input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lsoda.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_8a5ab182ea4a8ad6).

- [`math\ode\lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L34906)

  To reuse a context for a different problem (not continuing the current problem!), call lsoda_reset.

  **Call shape [`lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L34906):**

  ```lm2
  math\ode\liblsoda\lsoda_reset(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lsoda.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L450) · [lsoda.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_d9932705793db47b).

[All operator groups](../operators.en.md)
