# Differential equations

[All operator groups](../operators.en.md)

Group: `math\ode`.

<a id="library-science-extra-liblsoda"></a>
## liblsoda

Adaptive integration of ordinary differential equations with automatic stiff/nonstiff method selection.

[Library help](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/science_extra_liblsoda.lm3) · [Operation catalog](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx)

### Example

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
| `arg_ctx` | A prepared lsoda\_context\_t with neq=1, state=1, synchronous derivative callback ydot\[0\]=-y\[0\], and a successfully prepared option block. |
| `arg_y` | A writable one-double array initially containing 1.0. |
| `arg_t` | A writable native double initially containing 0.0. |
| `arg_tout` | `1.0` — Requested endpoint. |

Conditions of this example:

- Set itask=1, rtol\[0\]=1e-9 and atol\[0\]=1e-12 in live arrays; zero-initialize remaining option fields and check lsoda\_prepare.
- The derivative callback writes its output and returns during the C call; it cannot depend on an asynchronous Message result.
- The fixture keeps the context, callback, option block and arrays live, then calls lsoda\_free. The callback receives borrowed y and ydot arrays.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\ode\lsoda`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39) | `int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )` |
| [`math\ode\lsoda_create_ctx`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43) | `struct lsoda_context_t * lsoda_create_ctx ( )` |
| [`math\ode\lsoda_create_opt`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44) | `struct lsoda_opt_t * lsoda_create_opt ( )` |
| [`math\ode\lsoda_free`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40) | `void lsoda_free ( struct lsoda_context_t * ctx )` |
| [`math\ode\lsoda_free_opt`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41) | `void lsoda_free_opt ( struct lsoda_opt_t * opt )` |
| [`math\ode\lsoda_prepare`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37) | `int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )` |
| [`math\ode\lsoda_reset`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38) | `void lsoda_reset ( struct lsoda_context_t * ctx )` |

[All operator groups](../operators.en.md)
