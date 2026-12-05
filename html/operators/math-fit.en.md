# Curve fitting

[All operator groups](../operators.en.md)

Group: `math\fit`.

## Libraries

- [cmpfit](#library-base-cmpfit)
- [cminpack](#library-numeric-extra-cminpack)

<a id="library-base-cmpfit"></a>
## cmpfit

Levenberg-Marquardt fitting of residual functions with parameter bounds and fit diagnostics. The residual callback returns synchronously and must remain registered for the complete fit.

[Library help](../../docs/core_catalog/bindings/base_cmpfit.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_cmpfit.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_cmpfit.lmx)

### Example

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
| `funct` | `0` — A native null callback; this deliberately exercises MP\_ERR\_FUNC. |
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

[Example, result check and source references](../../docs/core_catalog/bindings/base_cmpfit.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\fit\mpfit`](../../third_party/lmx_c99_compact/vendor/cmpfit/mpfit.h#L172) | `extern int mpfit ( mp_func funct , int m , int npar , double * xall , mp_par * pars , mp_config * config , void * private_data , mp_result * result )` |

<a id="library-numeric-extra-cminpack"></a>
## cminpack

MINPACK nonlinear least-squares and root-finding routines, including a scaled norm that avoids unnecessary floating-point overflow and underflow.

[Library help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3) · [Operation catalog](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\fit\chkder`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L311) | `void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )` |
| [`math\fit\covar`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L343) | `void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )` |
| [`math\fit\covar1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L354) | `int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )` |
| [`math\fit\dogleg`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L359) | `void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )` |
| [`math\fit\dpmpar`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L316) | `double dpmpar ( int i )` |
| [`math\fit\enorm`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L319) | `double enorm ( int n , const double * x )` |
| [`math\fit\fdjac1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L334) | `int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )` |
| [`math\fit\fdjac2`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L325) | `int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )` |
| [`math\fit\hybrd`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L223) | `int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )` |
| [`math\fit\hybrd1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L215) | `int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )` |
| [`math\fit\hybrj`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L241) | `int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )` |
| [`math\fit\hybrj1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L233) | `int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )` |
| [`math\fit\lmder`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L282) | `int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )` |
| [`math\fit\lmder1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L273) | `int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )` |
| [`math\fit\lmdif`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L261) | `int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )` |
| [`math\fit\lmdif1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L252) | `int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )` |
| [`math\fit\lmpar`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L380) | `void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )` |
| [`math\fit\lmstr`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L302) | `int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )` |
| [`math\fit\lmstr1`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L294) | `int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )` |
| [`math\fit\qform`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L371) | `void qform ( int m , int n , double * q , int ldq , double * wa )` |
| [`math\fit\qrfac`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L363) | `void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )` |
| [`math\fit\qrsolv`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L367) | `void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )` |
| [`math\fit\r1mpyq`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L377) | `void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )` |
| [`math\fit\r1updt`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L374) | `void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )` |
| [`math\fit\rwupdt`](../../third_party/lmx_c99_compact/vendor/cminpack/include/cminpack.h#L385) | `void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )` |

[All operator groups](../operators.en.md)
