# Optimization

[All operator groups](../operators.en.md)

Group: `math\optimize`.

<a id="library-knowledge-extra-liblbfgs"></a>
## liblbfgs

Minimize differentiable objectives through a synchronous value-and-gradient callback and optional progress callback.

[Library help](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3) · [Operation catalog](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx)

### Example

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
| `x` | Sixteen zero lbfgsfloatval\_t values allocated with lbfgs\_malloc and kept suitably aligned. |
| `ptr_fx` | Writable lbfgsfloatval\_t initialized to a sentinel. |
| `proc_evaluate` | Admitted synchronous callback returning sum(x\[i\]\*x\[i\]) and writing g\[i\]=2\*x\[i\] for all n entries; no asynchronous Message exchange is used to produce its return. |
| `proc_progress` | Admitted null progress callback; no progress notifications are requested. |
| `instance` | Admitted null user pointer; the stated objective needs no external state. |
| `param` | Live parameter struct initialized with lbfgs\_parameter\_init, leaving default epsilon and orthantwise\_c=0. |

Conditions of this example:

- Use the actual configured lbfgsfloatval\_t representation in all buffers and callbacks; release x with lbfgs\_free.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\optimize\lbfgs`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L477) | Start a L-BFGS optimization. `int lbfgs ( int n , lbfgsfloatval_t * x , lbfgsfloatval_t * ptr_fx , lbfgs_evaluate_t proc_evaluate , lbfgs_progress_t proc_progress , void * instance , lbfgs_parameter_t * param )` |
| [`math\optimize\lbfgs_free`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L516) | Free an array of variables. `void lbfgs_free ( lbfgsfloatval_t * x )` |
| [`math\optimize\lbfgs_malloc`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L508) | Allocate an array for variables. `lbfgsfloatval_t * lbfgs_malloc ( int n )` |
| [`math\optimize\lbfgs_parameter_init`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L495) | Initialize L-BFGS parameters to the default values. `void lbfgs_parameter_init ( lbfgs_parameter_t * param )` |
| [`math\optimize\lbfgs_strerror`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L523) | Get string description of an lbfgs() return code. `const char * lbfgs_strerror ( int err )` |

[All operator groups](../operators.en.md)
