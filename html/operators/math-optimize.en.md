# Optimization

Optimization — the libLBFGS library.

[All operator groups](../operators.en.md)

Group: `math\optimize`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libLBFGS | [Help](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3) | [Catalog](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx) |

<a id="purpose-operations"></a>
## Minimization and optimization

- [`math\optimize\lbfgs`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L41) — Start a L-BFGS optimization.
- [`math\optimize\lbfgs_free`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L43) — Free an array of variables.
- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L44) — Allocate an array for variables.
- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L45) — Initialize L-BFGS parameters to the default values.
- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L47) — Get string description of an lbfgs() return code.

<a id="example-capi_3269b6dba5e31cab"></a>
### Example: `math\optimize\lbfgs`

Recognize the zero vector as the minimizer of sum(x[i]*x[i]) and return LBFGS_ALREADY_MINIMIZED.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_liblbfgs\capi_3269b6dba5e31cab(request := activeRequest)
```

The prepared request contains these native arguments:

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

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx)

[All operator groups](../operators.en.md)
