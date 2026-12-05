# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

Group: `math\fit`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| CMPFIT | [Help](../../docs/core_catalog/bindings/base_cmpfit.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_cmpfit.lm3) | [Catalog](../../docs/core_catalog/catalog/base_cmpfit.lmx) |
| CMinpack | [Help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3) | [Catalog](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx) |

## Contents

- [Model parameter fitting](#purpose-fit)
- [Parameters and workspace](#purpose-configuration)

<a id="purpose-fit"></a>
## Model parameter fitting

- [`math\fit\lmder`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L67)
- [`math\fit\lmder1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L68)
- [`math\fit\lmdif`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L69)
- [`math\fit\lmdif1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L70)
- [`math\fit\mpfit`](../../docs/core_catalog/catalog/base_cmpfit.lmx#L45)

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

[Example and result check](../../docs/core_catalog/bindings/base_cmpfit.help.lmx)

<a id="purpose-configuration"></a>
## Parameters and workspace

- [`math\fit\chkder`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L50)
- [`math\fit\covar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L56)
- [`math\fit\covar1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L57)
- [`math\fit\dogleg`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L58)
- [`math\fit\dpmpar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L59)
- [`math\fit\enorm`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L60)
- [`math\fit\fdjac1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L61)
- [`math\fit\fdjac2`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L62)
- [`math\fit\hybrd`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L63)
- [`math\fit\hybrd1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L64)
- [`math\fit\hybrj`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L65)
- [`math\fit\hybrj1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L66)
- [`math\fit\lmpar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L71)
- [`math\fit\lmstr`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L72)
- [`math\fit\lmstr1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L73)
- [`math\fit\qform`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L74)
- [`math\fit\qrfac`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L75)
- [`math\fit\qrsolv`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L76)
- [`math\fit\r1mpyq`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L77)
- [`math\fit\r1updt`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L78)
- [`math\fit\rwupdt`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L79)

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

[Example and result check](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx)

[All operator groups](../operators.en.md)
