# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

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

- `math\fit\lmstr1`
- `math\fit\lmstr`
- `math\fit\hybrj1`
- `math\fit\hybrj`
- `math\fit\hybrd1`
- `math\fit\hybrd`
- `math\fit\lmder`
- `math\fit\lmder1`
- `math\fit\lmdif`
- `math\fit\lmdif1`
- `math\fit\mpfit`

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

- `math\fit\chkder`
- `math\fit\covar`
- `math\fit\covar1`
- `math\fit\dogleg`
- `math\fit\dpmpar`
- `math\fit\enorm`
- `math\fit\fdjac1`
- `math\fit\fdjac2`
- `math\fit\lmpar`
- `math\fit\qform`
- `math\fit\qrfac`
- `math\fit\qrsolv`
- `math\fit\r1mpyq`
- `math\fit\r1updt`
- `math\fit\rwupdt`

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
