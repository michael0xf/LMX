# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\fit`.

Provide an initial estimate and a residual method for parameter fitting. `lmdif` and `lmder` solve nonlinear least-squares problems; `hybrd` and `hybrj` find a system's root. Jacobian variants receive that matrix from the application.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMPFIT | [Help](../../docs/core_catalog/bindings/base_cmpfit.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2879) | Levenberg-Marquardt fitting of residual functions with parameter bounds and fit diagnostics. |
| CMinpack | [Help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2016) | MINPACK nonlinear least-squares and root-finding routines, including a scaled norm that avoids unnecessary floating-point overflow and underflow. |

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

- [`math\fit\lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2498)

  **Call shape [`lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2498):**

  ```lm2
  math\fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0bc0c6425b59a728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmstr1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

- [`math\fit\lmstr`](../../docs/core_catalog/bindings/math.lm2#L2554)

  **Call shape [`lmstr`](../../docs/core_catalog/bindings/math.lm2#L2554):**

  ```lm2
  math\fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_b23100bb9a977a8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmstr](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

- [`math\fit\hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2414)

  **Call shape [`hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2414):**

  ```lm2
  math\fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7369ca7ac0515fd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrj1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

- [`math\fit\hybrj`](../../docs/core_catalog/bindings/math.lm2#L2466)

  **Call shape [`hybrj`](../../docs/core_catalog/bindings/math.lm2#L2466):**

  ```lm2
  math\fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_8171e2837f370054).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrj](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

- [`math\fit\hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2298)

  **Call shape [`hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2298):**

  ```lm2
  math\fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_2ba09feffb6cabc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrd1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

- [`math\fit\hybrd`](../../docs/core_catalog/bindings/math.lm2#L2274)

  **Call shape [`hybrd`](../../docs/core_catalog/bindings/math.lm2#L2274):**

  ```lm2
  math\fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ac25b6f8d8f3096c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrd](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

- [`math\fit\lmder`](../../docs/core_catalog/bindings/math.lm2#L2386)

  **Call shape [`lmder`](../../docs/core_catalog/bindings/math.lm2#L2386):**

  ```lm2
  math\fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_145d7be088dce97c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmder](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

- [`math\fit\lmder1`](../../docs/core_catalog/bindings/math.lm2#L2330)

  **Call shape [`lmder1`](../../docs/core_catalog/bindings/math.lm2#L2330):**

  ```lm2
  math\fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_426e4f1dc54bb345).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmder1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

- [`math\fit\lmdif`](../../docs/core_catalog/bindings/math.lm2#L2158)

  **Call shape [`lmdif`](../../docs/core_catalog/bindings/math.lm2#L2158):**

  ```lm2
  math\fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ebba22cf594ca118).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmdif](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

- [`math\fit\lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2186)

  **Call shape [`lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2186):**

  ```lm2
  math\fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cedcb3f6954005a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmdif1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

- [`math\fit\mpfit`](../../docs/core_catalog/bindings/math.lm2#L2902)

  External function prototype declarations

  **Call shape [`mpfit`](../../docs/core_catalog/bindings/math.lm2#L2902):**

  ```lm2
  math\fit\cmpfit\mpfit(input_funct input_m input_npar input_xall input_pars input_config input_private_data input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpfit.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=en#line-272)

  Source: [mpfit.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.c#L62) · [mpfit.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cmpfit.md#method-capi_093ab4309a828439).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Author's source: cmpfit](https://pages.physics.wisc.edu/~craigm/idl/cmpfit.html)

<a id="example-capi_093ab4309a828439"></a>
### Call template: `math\fit\mpfit`

Check the explicit missing-callback error before a fit can start.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        math\fit\cmpfit\mp_func: funct
        int: m
        int: npar
        @double: xall
        @math\fit\cmpfit\mp_par: pars
        @math\fit\cmpfit\mp_config: config
        @: private_data
        @math\fit\cmpfit\mp_result: result
        return: int
        run:
            return: math\fit\mpfit(funct m npar xall pars config private_data result)
```

Native inputs of this example:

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

The check expects the native result: `-17`.

[LMX example](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L83) · [LMX test](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L103)

Test execution status: `NOT_RUN`.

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

- [`math\fit\chkder`](../../docs/core_catalog/bindings/math.lm2#L2618)

  **Call shape [`chkder`](../../docs/core_catalog/bindings/math.lm2#L2618):**

  ```lm2
  math\fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chkder.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fchkder.c&lang=en#line-11)

  Source: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7774c65c31c0e1dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: chkder](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

- [`math\fit\covar`](../../docs/core_catalog/bindings/math.lm2#L2826)

  **Call shape [`covar`](../../docs/core_catalog/bindings/math.lm2#L2826):**

  ```lm2
  math\fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [covar.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar.c&lang=en#line-6)

  Source: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_124d7695c502971c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: covar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

- [`math\fit\covar1`](../../docs/core_catalog/bindings/math.lm2#L2642)

  **Call shape [`covar1`](../../docs/core_catalog/bindings/math.lm2#L2642):**

  ```lm2
  math\fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [covar1.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar1.c&lang=en#line-12)

  Source: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_87fc9bbdeb00a280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: covar1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

- [`math\fit\dogleg`](../../docs/core_catalog/bindings/math.lm2#L2591)

  **Call shape [`dogleg`](../../docs/core_catalog/bindings/math.lm2#L2591):**

  ```lm2
  math\fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dogleg.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdogleg.c&lang=en#line-13)

  Source: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cdfb1223f9c4875b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: dogleg](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

- [`math\fit\dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2074)

  **Call shape [`dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2074):**

  ```lm2
  math\fit\cminpack\dpmpar(input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dpmpar.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdpmpar.c&lang=en#line-9)

  Source: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_aa549ecdc1e6355d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: dpmpar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

- [`math\fit\enorm`](../../docs/core_catalog/bindings/math.lm2#L2566)

  **Call shape [`enorm`](../../docs/core_catalog/bindings/math.lm2#L2566):**

  ```lm2
  math\fit\cminpack\enorm(input_n input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [enorm.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fenorm.c&lang=en#line-98)

  Source: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a3b86c2a6774e584).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: enorm](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

- [`math\fit\fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218)

  **Call shape [`fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218):**

  ```lm2
  math\fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0938c6c6897a4a61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: fdjac1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

- [`math\fit\fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2102)

  **Call shape [`fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2102):**

  ```lm2
  math\fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_6597ddabd45c6292).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: fdjac2](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

- [`math\fit\lmpar`](../../docs/core_catalog/bindings/math.lm2#L2782)

  **Call shape [`lmpar`](../../docs/core_catalog/bindings/math.lm2#L2782):**

  ```lm2
  math\fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lmpar.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Flmpar.c&lang=en#line-11)

  Source: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_18d5e629fc8b1c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmpar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

- [`math\fit\qform`](../../docs/core_catalog/bindings/math.lm2#L2728)

  **Call shape [`qform`](../../docs/core_catalog/bindings/math.lm2#L2728):**

  ```lm2
  math\fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qform.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqform.c&lang=en#line-10)

  Source: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_c2c36b97ffc4f9f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qform](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

- [`math\fit\qrfac`](../../docs/core_catalog/bindings/math.lm2#L2711)

  **Call shape [`qrfac`](../../docs/core_catalog/bindings/math.lm2#L2711):**

  ```lm2
  math\fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrfac.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrfac.c&lang=en#line-12)

  Source: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a50d792843e5bdbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qrfac](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

- [`math\fit\qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2807)

  **Call shape [`qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2807):**

  ```lm2
  math\fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrsolv.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrsolv.c&lang=en#line-6)

  Source: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_1c4b0c1a60bf29d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qrsolv](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

- [`math\fit\r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2661)

  **Call shape [`r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2661):**

  ```lm2
  math\fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r1mpyq.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1mpyq.c&lang=en#line-11)

  Source: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_51818d7d8ba22d95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: r1mpyq](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

- [`math\fit\r1updt`](../../docs/core_catalog/bindings/math.lm2#L2684)

  **Call shape [`r1updt`](../../docs/core_catalog/bindings/math.lm2#L2684):**

  ```lm2
  math\fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [r1updt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1updt.c&lang=en#line-11)

  Source: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_714df8fa0032c0f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: r1updt](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

- [`math\fit\rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2751)

  **Call shape [`rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2751):**

  ```lm2
  math\fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rwupdt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Frwupdt.c&lang=en#line-11)

  Source: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0ae54311ed6ae7be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: rwupdt](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

<a id="example-capi_a3b86c2a6774e584"></a>
### Call template: `math\fit\enorm`

Measure the Euclidean norm of the double-precision residual vector [3,4].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: n
        const_double_ptr: x
        return: double
        run:
            return: math\fit\enorm(n x)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `n` | `2` — Number of vector elements. |
| `x` | An admitted contiguous array of two native doubles, 3.0 and 4.0. |

Conditions of this example:

- Use the double-precision CMINPACK profile matching the catalog declaration.
- The input vector is borrowed read-only for the duration of the call.

The check expects the native result: `5.0`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L53) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L67)

Test execution status: `NOT_RUN`.
