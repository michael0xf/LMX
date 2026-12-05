# Differential equations

Solving ordinary differential equation systems — the liblsoda library.

[All operator groups](../operators.en.md)

Group: `math\ode`.

Adaptive integration of ordinary differential equations with automatic selection between stiff and nonstiff methods.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liblsoda | [Help](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx) | [Adapters](../../docs/core_catalog/bindings/science_extra_liblsoda.lm3) | [Catalog](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx) |

## Contents

- [Problem creation and preparation](#purpose-setup)
- [Differential equation integration](#purpose-integration)
- [Resetting and resource release](#purpose-cleanup)

<a id="purpose-setup"></a>
## Problem creation and preparation

Create the context, configure its options and prepare the integration problem.

- [`math\ode\lsoda_create_ctx`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L43) — Allocate a solver context.
- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L44) — Allocate a solver option block.
- [`math\ode\lsoda_prepare`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L47) — Check options and allocate solver working storage.

<a id="purpose-integration"></a>
## Differential equation integration

Advance the solution of an ordinary differential equation system to a specified time.

- [`math\ode\lsoda`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L42) — Numerically integrate a system of ordinary differential equations to the specified time.

<a id="example-capi_beaed5e4b0c57a46"></a>
### Example: `math\ode\lsoda`

Integrate y'=-y from y(0)=1 to t=1 with one equation; check the native completion state 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_science_extra_liblsoda\capi_beaed5e4b0c57a46(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_ctx` | A prepared lsoda_context_t with neq=1, state=1, synchronous derivative callback ydot[0]=-y[0], and a successfully prepared option block. |
| `arg_y` | A writable one-double array initially containing 1.0. |
| `arg_t` | A writable native double initially containing 0.0. |
| `arg_tout` | `1.0` — Requested endpoint. |

Conditions of this example:

- Set itask=1, rtol[0]=1e-9 and atol[0]=1e-12 in live arrays; zero-initialize remaining option fields and check lsoda_prepare.
- The callback synchronously computes the derivative and writes its result during the native function call.
- The fixture keeps the context, callback, option block and arrays live, then calls lsoda_free. The callback receives borrowed y and ydot arrays.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx)

<a id="purpose-cleanup"></a>
## Resetting and resource release

Reset the integrator and release its context and options.

- [`math\ode\lsoda_free`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L45) — Release solver working storage; the caller retains the context object itself.
- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L46) — Release the `atol` and `rtol` arrays and the option block.
- [`math\ode\lsoda_reset`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L48) — Reset the context for a new problem while retaining options and allocated storage.

[All operator groups](../operators.en.md)
