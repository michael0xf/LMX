# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\fit`.

Provide an initial estimate and a residual method for parameter fitting. `lmdif` and `lmder` solve nonlinear least-squares problems; `hybrd` and `hybrj` find a system's root. Jacobian variants receive that matrix from the application.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMPFIT | [Help](../../docs/core_catalog/bindings/base_cmpfit.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_cmpfit.lm3) | Levenberg-Marquardt fitting of residual functions with parameter bounds and fit diagnostics. |
| CMinpack | [Help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3) | MINPACK nonlinear least-squares and root-finding routines, including a scaled norm that avoids unnecessary floating-point overflow and underflow. |

## Contents

- [Parameter fitting and system roots](#purpose-fit)
- [Parameters and workspace](#purpose-configuration)

<a id="purpose-fit"></a>
## Parameter fitting and system roots

| Arguments | Meaning and use |
| --- | --- |
| `n`, `m`, `x` | Parameter count, function/residual count and parameter array: initial estimate on input, solution on output. |
| `fvec`, `fjac`, `ldfjac` | Function/residual values and Jacobian; `ldfjac` is the Jacobian storage’s leading dimension. |
| `p` | User data passed to function/Jacobian callbacks. |
| `tol`, `xtol`, `ftol`, `gtol`, `maxfev` | Stopping tolerances and function-evaluation limit. |
| `diag`, `mode`, `factor` | Parameter scales, scale-selection mode and initial step-region size. |
| `wa`, `wa1`, `wa2`, `wa3`, `wa4`, `lwa`, `ipvt`, `qtf` | Work arrays, their available length and factorization results; capacity depends on the solver and n/m. |
| `nfev`, `njev`, `nprint` | Output function/Jacobian counters and diagnostic-callback interval. |

- [`math\fit\lmstr1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L650)
- [`math\fit\lmstr`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L615)
- [`math\fit\hybrj1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L457)
- [`math\fit\hybrj`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L424)
- [`math\fit\hybrd1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L405)
- [`math\fit\hybrd`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L370)
- [`math\fit\lmder`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L478)
- [`math\fit\lmder1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L513)
- [`math\fit\lmdif`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L536)
- [`math\fit\lmdif1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L571)
- [`math\fit\mpfit`](../../docs/core_catalog/bindings/base_cmpfit.lm3#L18)

<a id="example-capi_093ab4309a828439"></a>
### Example: `math\fit\mpfit`

Check the explicit missing-callback error before a fit can start.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_cmpfit\capi_093ab4309a828439(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `funct` | `0` — A native null callback; this deliberately exercises MP_ERR_FUNC. |
| `m` | `1` — One residual slot, unused because callback validation fails first. |
| `npar` | `1` — One parameter slot, unused because callback validation fails first. |
| `xall` | `0` — Native null, unused on this early error path. |
| `pars` | `0` — Native null parameter constraints. |
| `config` | `0` — Native null configuration selects defaults. |
| `private_data` | `0` — Native null user data. |
| `result` | `0` — Native null result output. |

Conditions of this example:

- Admit an optional native null function pointer; do not substitute an asynchronous Message handler for a C return-value callback.

The example check expects: `-17`.

[LMX example](../../docs/core_catalog/bindings/base_cmpfit.help.lmx#L73) · [LMX test](../../docs/core_catalog/bindings/base_cmpfit.help.lmx#L90)


<a id="purpose-configuration"></a>
## Parameters and workspace

Workspace size depends on the number of parameters and residuals. Tolerances define stopping conditions, and a completion code describes the fit's outcome.

| Arguments | Meaning and use |
| --- | --- |
| `m`, `n`, `x`, `fvec` | Problem dimensions, evaluation point and function values. |
| `fjac`, `ldfjac`, `r`, `ldr` | Jacobian/triangular factor and each storage’s leading dimension. |
| `diag`, `delta`, `par` | Scaling, allowed step radius and Levenberg–Marquardt parameter. |
| `wa`, `wa1`, `wa2`, `sdiag`, `qtb`, `ipvt` | Work buffers, diagonal/transformed right-hand vector and column permutation. |
| `tol`, `epsfcn`, `p` | Tolerance, estimated relative function error and callback user data. |

- [`math\fit\chkder`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L236)
- [`math\fit\covar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L257)
- [`math\fit\covar1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L274)
- [`math\fit\dogleg`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L293)
- [`math\fit\dpmpar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L226)
- [`math\fit\enorm`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L313)
- [`math\fit\fdjac1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L326)
- [`math\fit\fdjac2`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L349)
- [`math\fit\lmpar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L592)
- [`math\fit\qform`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L673)
- [`math\fit\qrfac`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L689)
- [`math\fit\qrsolv`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L710)
- [`math\fit\r1mpyq`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L730)
- [`math\fit\r1updt`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L747)
- [`math\fit\rwupdt`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L766)

<a id="example-capi_a3b86c2a6774e584"></a>
### Example: `math\fit\enorm`

Measure the Euclidean norm of the double-precision residual vector [3,4].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_cminpack\capi_a3b86c2a6774e584(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_n` | `2` — Number of vector elements. |
| `arg_x` | An admitted contiguous array of two native doubles, 3.0 and 4.0. |

Conditions of this example:

- Use the double-precision CMINPACK profile matching the catalog declaration.
- The input vector is borrowed read-only for the duration of the call.

The example check expects: `5.0`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx#L66)


[All operator groups](../operators.en.md)
