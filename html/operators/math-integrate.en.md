# Numerical integration

[All operator groups](../operators.en.md)

Group: `math\integrate`.

## Libraries

- [cquadpack](#library-base-cquadpack)
- [sparse_grid_hw](#library-base-sparse-grid-hw)
- [stroud_rule](#library-base-stroud-rule)

<a id="library-base-cquadpack"></a>
## cquadpack

Adaptive quadrature and weighting functions behind collection-prefixed entry points. Integrand callbacks return a scalar synchronously.

[Library help](../../docs/core_catalog/bindings/base_cquadpack.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_cquadpack.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_cquadpack.lmx)

### Example

Evaluate the Cauchy weight 1/(x-c) at x=3 and c=1.

```lmx
Examples:
    usage:
        double: x 3.0
        double: c 1.0
        double: p2 0.0
        double: p3 0.0
        double: p4 0.0
        int: kp 0
        return: double
        run:
            return: C99Direct_capi_1ac1cfcc2ebda39f\invoke(x := x; c := c; p2 := p2; p3 := p3; p4 := p4; kp := kp)
```

The example check expects: `0.5`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_cquadpack.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `c99_quad.h`

| Operation | Reference and C signature |
| --- | --- |
| [`math\integrate\c99_quad_dqagi`](../../third_party/lmx_c99_compact/include/c99_quad.h#L23) | `double c99_quad_dqagi ( c99_quad_1d_func func , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier )` |
| [`math\integrate\c99_quad_dqags`](../../third_party/lmx_c99_compact/include/c99_quad.h#L20) | `double c99_quad_dqags ( c99_quad_1d_func func , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier )` |
| [`math\integrate\c99_quad_dqk21`](../../third_party/lmx_c99_compact/include/c99_quad.h#L26) | `double c99_quad_dqk21 ( c99_quad_1d_func func , double a , double b , double * abserr , double * resabs , double * resasc )` |
| [`math\integrate\c99_quad_qmc_sobol`](../../third_party/lmx_c99_compact/include/c99_quad.h#L34) | `double c99_quad_qmc_sobol ( c99_quad_nd_func func , int dim , int num_samples , void * userdata )` |

#### `lmx_quadpack.h`

| Operation | Reference and C signature |
| --- | --- |
| [`math\integrate\lmx_quadpack_G_K15`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L12) | `double lmx_quadpack_G_K15 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K15I`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L26) | `double lmx_quadpack_G_K15I ( lmx_quadpack_dq_function_type f , double boun , int inf , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K15W`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L30) | `double lmx_quadpack_G_K15W ( lmx_quadpack_dq_function_type f , double w ( ) , double p1 , double p2 , double p3 , double p4 , int kp , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K21`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L14) | `double lmx_quadpack_G_K21 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K31`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L16) | `double lmx_quadpack_G_K31 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K41`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L18) | `double lmx_quadpack_G_K41 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K51`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L20) | `double lmx_quadpack_G_K51 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_G_K61`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L22) | `double lmx_quadpack_G_K61 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqag`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L45) | `double lmx_quadpack_dqag ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqage`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L47) | `double lmx_quadpack_dqage ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , int * last , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqagi`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L37) | `double lmx_quadpack_dqagi ( lmx_quadpack_dq_function_type f , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqagp`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L41) | `double lmx_quadpack_dqagp ( lmx_quadpack_dq_function_type f , double a , double b , int npts2 , double * points , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqags`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L39) | `double lmx_quadpack_dqags ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawc`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L82) | `double lmx_quadpack_dqawc ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawce`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L84) | `double lmx_quadpack_dqawce ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawf`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L66) | `double lmx_quadpack_dqawf ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawfe`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L63) | `double lmx_quadpack_dqawfe ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , int limlst , int maxp1 , double * abserr , int * neval , int * ier , double * rslst , double * erlist , int * ierlst , double * * chebmo , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawo`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L68) | `double lmx_quadpack_dqawo ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqaws`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L70) | `double lmx_quadpack_dqaws ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqawse`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L72) | `double lmx_quadpack_dqawse ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqc25c`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L80) | `double lmx_quadpack_dqc25c ( lmx_quadpack_dq_function_type f , double a , double b , double c , double * abserr , int * krul , int * neval , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqc25o`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L56) | `double lmx_quadpack_dqc25o ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , int nrmom , int maxp1 , int ksave , double * abserr , int * neval , double * resabs , double * resasc , int * momcom , double * * chebmo , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqc25s`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L77) | `double lmx_quadpack_dqc25s ( lmx_quadpack_dq_function_type f , double a , double b , double bl , double br , double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , double * abserr , double * resasc , int wgtfunc , int * nev , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqcheb`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L55) | `void lmx_quadpack_dqcheb ( double * x , double * fval , double * cheb12 , double * cheb24 )` |
| [`math\integrate\lmx_quadpack_dqext`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L33) | `double lmx_quadpack_dqext ( int * n , double epstab [ ] , double * abserr , double res3la [ ] , int * nres )` |
| [`math\integrate\lmx_quadpack_dqfour`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L59) | `double lmx_quadpack_dqfour ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , int icall , int maxp1 , double * abserr , int * neval , int * ier , int * momcom , double * * chebmo , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqmomo`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L75) | `void lmx_quadpack_dqmomo ( double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , int wgtfunc )` |
| [`math\integrate\lmx_quadpack_dqng`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L43) | `double lmx_quadpack_dqng ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )` |
| [`math\integrate\lmx_quadpack_dqsort`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L35) | `void lmx_quadpack_dqsort ( int limit , int last , int * maxerr , double * ermax , double elist [ ] , int iord [ ] , int * nrmax )` |
| [`math\integrate\lmx_quadpack_dqwgtc`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L49) | `double lmx_quadpack_dqwgtc ( double x , double c , double p2 , double p3 , double p4 , int kp )` |
| [`math\integrate\lmx_quadpack_dqwgto`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L51) | `double lmx_quadpack_dqwgto ( double x , double omega , double p2 , double p3 , double p4 , int integr )` |
| [`math\integrate\lmx_quadpack_dqwgts`](../../third_party/lmx_c99_compact/include/lmx_quadpack.h#L53) | `double lmx_quadpack_dqwgts ( double x , double a , double b , double alpha , double beta , int integr )` |

<a id="library-base-sparse-grid-hw"></a>
## sparse_grid_hw

Clenshaw-Curtis and other sparse-grid rules for multivariate quadrature. Rule levels and dimensionality must satisfy the published domain.

[Library help](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx)

### Example

Compute the Clenshaw-Curtis exponential rule order at level 3.

```lmx
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: C99Direct_capi_3f328afa80aba66f\invoke(l := l)
```

The example check expects: `5`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\integrate\lmx_sparse_cc`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11) | `void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_cce_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8) | `int lmx_sparse_cce_order ( int l )` |
| [`math\integrate\lmx_sparse_ccl_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9) | `int lmx_sparse_ccl_order ( int l )` |
| [`math\integrate\lmx_sparse_ccs_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10) | `int lmx_sparse_ccs_order ( int l )` |
| [`math\integrate\lmx_sparse_fn_integral`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12) | `double lmx_sparse_fn_integral ( int d )` |
| [`math\integrate\lmx_sparse_fn_value`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13) | `double * lmx_sparse_fn_value ( int d , int n , double x [ ] )` |
| [`math\integrate\lmx_sparse_fu_integral`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14) | `double lmx_sparse_fu_integral ( int d )` |
| [`math\integrate\lmx_sparse_fu_value`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15) | `double * lmx_sparse_fu_value ( int d , int n , double x [ ] )` |
| [`math\integrate\lmx_sparse_get_seq`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16) | `int * lmx_sparse_get_seq ( int d , int norm , int seq_num )` |
| [`math\integrate\lmx_sparse_gqn`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17) | `void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_gqn2_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19) | `int lmx_sparse_gqn2_order ( int l )` |
| [`math\integrate\lmx_sparse_gqn_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18) | `int lmx_sparse_gqn_order ( int l )` |
| [`math\integrate\lmx_sparse_gqu`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20) | `void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_gqu_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21) | `int lmx_sparse_gqu_order ( int l )` |
| [`math\integrate\lmx_sparse_i4_choose`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22) | `int lmx_sparse_i4_choose ( int n , int k )` |
| [`math\integrate\lmx_sparse_i4_factorial2`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23) | `int lmx_sparse_i4_factorial2 ( int n )` |
| [`math\integrate\lmx_sparse_i4_max`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24) | `int lmx_sparse_i4_max ( int i1 , int i2 )` |
| [`math\integrate\lmx_sparse_i4_min`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25) | `int lmx_sparse_i4_min ( int i1 , int i2 )` |
| [`math\integrate\lmx_sparse_i4_mop`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26) | `int lmx_sparse_i4_mop ( int i )` |
| [`math\integrate\lmx_sparse_i4_power`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27) | `int lmx_sparse_i4_power ( int i , int j )` |
| [`math\integrate\lmx_sparse_i4mat_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28) | `void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_i4mat_print_some`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29) | `void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )` |
| [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31) | `int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )` |
| [`math\integrate\lmx_sparse_i4vec_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32) | `void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_i4vec_product`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33) | `int lmx_sparse_i4vec_product ( int n , int a [ ] )` |
| [`math\integrate\lmx_sparse_i4vec_sum`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34) | `int lmx_sparse_i4vec_sum ( int n , int a [ ] )` |
| [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35) | `void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_kpn`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36) | `void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_kpn_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37) | `int lmx_sparse_kpn_order ( int l )` |
| [`math\integrate\lmx_sparse_kpu`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38) | `void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_kpu_order`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39) | `int lmx_sparse_kpu_order ( int l )` |
| [`math\integrate\lmx_sparse_num_seq`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40) | `int lmx_sparse_num_seq ( int n , int k )` |
| [`math\integrate\lmx_sparse_nwspgr`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41) | `void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )` |
| [`math\integrate\lmx_sparse_nwspgr_size`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44) | `int lmx_sparse_nwspgr_size ( int rule_order ( int l ) , int dim , int k )` |
| [`math\integrate\lmx_sparse_quad_rule_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45) | `void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )` |
| [`math\integrate\lmx_sparse_r8_uniform_01`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46) | `double lmx_sparse_r8_uniform_01 ( int * seed )` |
| [`math\integrate\lmx_sparse_r8cvv_offset`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47) | `int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )` |
| [`math\integrate\lmx_sparse_r8cvv_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48) | `void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )` |
| [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49) | `double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )` |
| [`math\integrate\lmx_sparse_r8cvv_rset`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50) | `void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )` |
| [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51) | `double * lmx_sparse_r8mat_normal_01_new ( int m , int n , int * seed )` |
| [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52) | `void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53) | `void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )` |
| [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55) | `double * lmx_sparse_r8mat_uniform_01_new ( int m , int n , int * seed )` |
| [`math\integrate\lmx_sparse_r8vec_copy`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56) | `void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )` |
| [`math\integrate\lmx_sparse_r8vec_direct_product`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57) | `void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )` |
| [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59) | `void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )` |
| [`math\integrate\lmx_sparse_r8vec_dot_product`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61) | `double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )` |
| [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62) | `double * lmx_sparse_r8vec_normal_01_new ( int n , int * seed )` |
| [`math\integrate\lmx_sparse_r8vec_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63) | `void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_r8vec_sum`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64) | `double lmx_sparse_r8vec_sum ( int n , double a [ ] )` |
| [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65) | `void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )` |
| [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66) | `double * lmx_sparse_r8vec_uniform_01_new ( int n , int * seed )` |
| [`math\integrate\lmx_sparse_rule_adjust`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67) | `void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_rule_sort`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69) | `void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_sparse_sort_heap_external`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70) | `void lmx_sparse_sort_heap_external ( int n , int * indx , int * i , int * j , int isgn )` |
| [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71) | `int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )` |
| [`math\integrate\lmx_sparse_tensor_product`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72) | `void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )` |
| [`math\integrate\lmx_sparse_tensor_product_cell`](../../third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74) | `void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )` |

<a id="library-base-stroud-rule"></a>
## stroud_rule

Multidimensional integration rules and region-volume helpers under collection-prefixed names. Callback functions must honor the synchronous numeric contract.

[Library help](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_stroud_rule.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_stroud_rule.lmx)

### Example

Compute the volume of the three-dimensional unit ball.

```lmx
Examples:
    usage:
        return: double
        run:
            return: C99Direct_capi_2b4c9c5c84be171a\invoke()
```

Expected value used by the example check: `4.1887902047863905`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\integrate\lmx_stroud_ball_f1_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L8) | `double lmx_stroud_ball_f1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )` |
| [`math\integrate\lmx_stroud_ball_f3_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L10) | `double lmx_stroud_ball_f3_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )` |
| [`math\integrate\lmx_stroud_ball_monomial_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L12) | `double lmx_stroud_ball_monomial_nd ( int n , int p [ ] , double r )` |
| [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L13) | `double lmx_stroud_ball_unit_07_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L14) | `double lmx_stroud_ball_unit_14_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L15) | `double lmx_stroud_ball_unit_15_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L16) | `double lmx_stroud_ball_unit_f1_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L17) | `double lmx_stroud_ball_unit_f3_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L18) | `double lmx_stroud_ball_unit_volume_3d ( void )` |
| [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L19) | `double lmx_stroud_ball_unit_volume_nd ( int n )` |
| [`math\integrate\lmx_stroud_ball_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L20) | `double lmx_stroud_ball_volume_3d ( double r )` |
| [`math\integrate\lmx_stroud_ball_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L21) | `double lmx_stroud_ball_volume_nd ( int n , double r )` |
| [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L22) | `double lmx_stroud_c1_geg_monomial_integral ( double alpha , int expon )` |
| [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L23) | `double lmx_stroud_c1_jac_monomial_integral ( double alpha , double beta , int expon )` |
| [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L24) | `double lmx_stroud_c1_leg_monomial_integral ( int expon )` |
| [`math\integrate\lmx_stroud_circle_annulus`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L25) | `double lmx_stroud_circle_annulus ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , int nr )` |
| [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L27) | `double lmx_stroud_circle_annulus_area_2d ( double radius1 , double radius2 )` |
| [`math\integrate\lmx_stroud_circle_annulus_sector`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L28) | `double lmx_stroud_circle_annulus_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , double theta1 , double theta2 , int nr )` |
| [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L31) | `double lmx_stroud_circle_annulus_sector_area_2d ( double radius1 , double radius2 , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_circle_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L33) | `double lmx_stroud_circle_area_2d ( double r )` |
| [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L34) | `double lmx_stroud_circle_cap_area_2d ( double r , double h )` |
| [`math\integrate\lmx_stroud_circle_cum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L35) | `double lmx_stroud_circle_cum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int order )` |
| [`math\integrate\lmx_stroud_circle_rt_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L37) | `void lmx_stroud_circle_rt_set ( int rule , int nr , int nt , int nc , double ra [ ] , double rw [ ] , double ta [ ] , double tw [ ] , double * cw )` |
| [`math\integrate\lmx_stroud_circle_rt_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L39) | `void lmx_stroud_circle_rt_size ( int rule , int * nr , int * nt , int * nc )` |
| [`math\integrate\lmx_stroud_circle_rt_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L40) | `double lmx_stroud_circle_rt_sum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int nr , double ra [ ] , double rw [ ] , int nt , double ta [ ] , double tw [ ] , double zw )` |
| [`math\integrate\lmx_stroud_circle_sector`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L43) | `double lmx_stroud_circle_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius , double theta1 , double theta2 , int nr )` |
| [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L45) | `double lmx_stroud_circle_sector_area_2d ( double r , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L46) | `double lmx_stroud_circle_triangle_area_2d ( double r , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_circle_xy_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L47) | `void lmx_stroud_circle_xy_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_circle_xy_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L49) | `int lmx_stroud_circle_xy_size ( int rule )` |
| [`math\integrate\lmx_stroud_circle_xy_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L50) | `double lmx_stroud_circle_xy_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_cn_geg_00_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L52) | `void lmx_stroud_cn_geg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L53) | `int lmx_stroud_cn_geg_00_1_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_cn_geg_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L54) | `void lmx_stroud_cn_geg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L55) | `int lmx_stroud_cn_geg_01_1_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L56) | `void lmx_stroud_cn_geg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L57) | `int lmx_stroud_cn_geg_02_xiu_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L58) | `void lmx_stroud_cn_geg_03_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L59) | `int lmx_stroud_cn_geg_03_xiu_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L60) | `double lmx_stroud_cn_geg_monomial_integral ( int n , double alpha , int expon [ ] )` |
| [`math\integrate\lmx_stroud_cn_jac_00_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L61) | `void lmx_stroud_cn_jac_00_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L63) | `int lmx_stroud_cn_jac_00_1_size ( int n , double alpha , double beta )` |
| [`math\integrate\lmx_stroud_cn_jac_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L64) | `void lmx_stroud_cn_jac_01_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L66) | `int lmx_stroud_cn_jac_01_1_size ( int n , double alpha , double beta )` |
| [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L69) | `void lmx_stroud_cn_jac_02_xiu ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L71) | `int lmx_stroud_cn_jac_02_xiu_size ( int n , double alpha , double beta )` |
| [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L67) | `double lmx_stroud_cn_jac_monomial_integral ( int n , double alpha , double beta , int expon [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L72) | `void lmx_stroud_cn_leg_01_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L73) | `int lmx_stroud_cn_leg_01_1_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L74) | `void lmx_stroud_cn_leg_02_xiu ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L75) | `int lmx_stroud_cn_leg_02_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_03_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L76) | `void lmx_stroud_cn_leg_03_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L77) | `int lmx_stroud_cn_leg_03_1_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L78) | `void lmx_stroud_cn_leg_03_xiu ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L79) | `int lmx_stroud_cn_leg_03_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_05_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L80) | `void lmx_stroud_cn_leg_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L81) | `int lmx_stroud_cn_leg_05_1_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_05_2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L82) | `void lmx_stroud_cn_leg_05_2 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L83) | `int lmx_stroud_cn_leg_05_2_size ( int n )` |
| [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L84) | `double lmx_stroud_cn_leg_monomial_integral ( int n , int expon [ ] )` |
| [`math\integrate\lmx_stroud_cone_unit_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L85) | `double lmx_stroud_cone_unit_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_cone_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L86) | `double lmx_stroud_cone_volume_3d ( double r , double h )` |
| [`math\integrate\lmx_stroud_cube_shell_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L87) | `double lmx_stroud_cube_shell_nd ( double func ( int n , double x [ ] ) , int n , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L89) | `double lmx_stroud_cube_shell_volume_nd ( int n , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_cube_unit_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L90) | `double lmx_stroud_cube_unit_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_cube_unit_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L91) | `void lmx_stroud_cube_unit_nd ( double func ( int n , double x [ ] ) , double qa [ ] , double qb [ ] , int n , int k )` |
| [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L93) | `double lmx_stroud_cube_unit_volume_nd ( int n )` |
| [`math\integrate\lmx_stroud_ellipse_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L94) | `double lmx_stroud_ellipse_area_2d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L95) | `double lmx_stroud_ellipse_circumference_2d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L96) | `double lmx_stroud_ellipse_eccentricity_2d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L97) | `double lmx_stroud_ellipsoid_volume_3d ( double r1 , double r2 , double r3 )` |
| [`math\integrate\lmx_stroud_en_r2_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L99) | `void lmx_stroud_en_r2_01_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L98) | `int lmx_stroud_en_r2_01_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L101) | `void lmx_stroud_en_r2_02_xiu ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L100) | `int lmx_stroud_en_r2_02_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_03_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L103) | `void lmx_stroud_en_r2_03_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L102) | `int lmx_stroud_en_r2_03_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_03_2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L105) | `void lmx_stroud_en_r2_03_2 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L104) | `int lmx_stroud_en_r2_03_2_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L106) | `void lmx_stroud_en_r2_03_xiu ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L107) | `int lmx_stroud_en_r2_03_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L109) | `void lmx_stroud_en_r2_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L108) | `int lmx_stroud_en_r2_05_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L111) | `void lmx_stroud_en_r2_05_2 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L110) | `int lmx_stroud_en_r2_05_2_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_3`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L113) | `void lmx_stroud_en_r2_05_3 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L112) | `int lmx_stroud_en_r2_05_3_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_4`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L115) | `void lmx_stroud_en_r2_05_4 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L114) | `int lmx_stroud_en_r2_05_4_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_5`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L117) | `void lmx_stroud_en_r2_05_5 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L116) | `int lmx_stroud_en_r2_05_5_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_05_6`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L119) | `void lmx_stroud_en_r2_05_6 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L118) | `int lmx_stroud_en_r2_05_6_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_07_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L121) | `void lmx_stroud_en_r2_07_1 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L120) | `int lmx_stroud_en_r2_07_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_07_2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L123) | `void lmx_stroud_en_r2_07_2 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L122) | `int lmx_stroud_en_r2_07_2_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_07_3`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L125) | `void lmx_stroud_en_r2_07_3 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L124) | `int lmx_stroud_en_r2_07_3_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_09_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L127) | `void lmx_stroud_en_r2_09_1 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L126) | `int lmx_stroud_en_r2_09_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_11_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L129) | `void lmx_stroud_en_r2_11_1 ( int n , int option , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L128) | `int lmx_stroud_en_r2_11_1_size ( int n )` |
| [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L130) | `double lmx_stroud_en_r2_monomial_integral ( int n , int alpha [ ] )` |
| [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L131) | `double lmx_stroud_ep1_glg_monomial_integral ( int expon , double alpha )` |
| [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L132) | `double lmx_stroud_ep1_lag_monomial_integral ( int expon )` |
| [`math\integrate\lmx_stroud_epn_glg_00_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L133) | `void lmx_stroud_epn_glg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L134) | `int lmx_stroud_epn_glg_00_1_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_epn_glg_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L135) | `void lmx_stroud_epn_glg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L136) | `int lmx_stroud_epn_glg_01_1_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L137) | `void lmx_stroud_epn_glg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L138) | `int lmx_stroud_epn_glg_02_xiu_size ( int n , double alpha )` |
| [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L139) | `double lmx_stroud_epn_glg_monomial_integral ( int n , int expon [ ] , double alpha )` |
| [`math\integrate\lmx_stroud_epn_lag_00_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L140) | `void lmx_stroud_epn_lag_00_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L141) | `int lmx_stroud_epn_lag_00_1_size ( int n )` |
| [`math\integrate\lmx_stroud_epn_lag_01_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L142) | `void lmx_stroud_epn_lag_01_1 ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L143) | `int lmx_stroud_epn_lag_01_1_size ( int n )` |
| [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L144) | `void lmx_stroud_epn_lag_02_xiu ( int n , int o , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L145) | `int lmx_stroud_epn_lag_02_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L146) | `double lmx_stroud_epn_lag_monomial_integral ( int n , int expon [ ] )` |
| [`math\integrate\lmx_stroud_gw_02_xiu`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L147) | `void lmx_stroud_gw_02_xiu ( int n , int o , double gamma0 , double delta0 , double c1 , double volume_1d , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L149) | `int lmx_stroud_gw_02_xiu_size ( int n )` |
| [`math\integrate\lmx_stroud_hexagon_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L150) | `double lmx_stroud_hexagon_area_2d ( double r )` |
| [`math\integrate\lmx_stroud_hexagon_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L151) | `double lmx_stroud_hexagon_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L153) | `double lmx_stroud_hexagon_unit_area_2d ( void )` |
| [`math\integrate\lmx_stroud_hexagon_unit_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L154) | `void lmx_stroud_hexagon_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_hexagon_unit_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L156) | `int lmx_stroud_hexagon_unit_size ( int rule )` |
| [`math\integrate\lmx_stroud_i4_factorial`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L157) | `int lmx_stroud_i4_factorial ( int n )` |
| [`math\integrate\lmx_stroud_i4_factorial2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L158) | `int lmx_stroud_i4_factorial2 ( int n )` |
| [`math\integrate\lmx_stroud_i4_max`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L159) | `int lmx_stroud_i4_max ( int i1 , int i2 )` |
| [`math\integrate\lmx_stroud_i4_min`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L160) | `int lmx_stroud_i4_min ( int i1 , int i2 )` |
| [`math\integrate\lmx_stroud_i4_power`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L161) | `int lmx_stroud_i4_power ( int i , int j )` |
| [`math\integrate\lmx_stroud_i4vec_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L162) | `int lmx_stroud_i4vec_sum ( int n , int a [ ] )` |
| [`math\integrate\lmx_stroud_i4vec_zero`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L163) | `void lmx_stroud_i4vec_zero ( int n , int a [ ] )` |
| [`math\integrate\lmx_stroud_ksub_next2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L164) | `void lmx_stroud_ksub_next2 ( int n , int k , int a [ ] , int * in , int * iout )` |
| [`math\integrate\lmx_stroud_legendre_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L165) | `void lmx_stroud_legendre_set ( int order , double xtab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_legendre_set_x1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L166) | `void lmx_stroud_legendre_set_x1 ( int order , double xtab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_legendre_set_x2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L167) | `void lmx_stroud_legendre_set_x2 ( int order , double xtab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_lens_half_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L168) | `double lmx_stroud_lens_half_2d ( double func ( double x , double y ) , double center [ 2 ] , double r , double theta1 , double theta2 , int order )` |
| [`math\integrate\lmx_stroud_lens_half_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L170) | `double lmx_stroud_lens_half_area_2d ( double r , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L171) | `double lmx_stroud_lens_half_h_area_2d ( double r , double h )` |
| [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L172) | `double lmx_stroud_lens_half_w_area_2d ( double r , double w )` |
| [`math\integrate\lmx_stroud_monomial_value`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L173) | `double * lmx_stroud_monomial_value ( int dim_num , int point_num , double x [ ] , int expon [ ] )` |
| [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L174) | `double lmx_stroud_octahedron_unit_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L175) | `double lmx_stroud_octahedron_unit_volume_nd ( int n )` |
| [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L176) | `double lmx_stroud_parallelipiped_volume_3d ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )` |
| [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L177) | `double lmx_stroud_parallelipiped_volume_nd ( int n , double v [ ] )` |
| [`math\integrate\lmx_stroud_polygon_1_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L178) | `double lmx_stroud_polygon_1_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_polygon_x_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L179) | `double lmx_stroud_polygon_x_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_polygon_xx_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L180) | `double lmx_stroud_polygon_xx_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_polygon_xy_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L181) | `double lmx_stroud_polygon_xy_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_polygon_y_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L182) | `double lmx_stroud_polygon_y_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_polygon_yy_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L183) | `double lmx_stroud_polygon_yy_2d ( int n , double x [ ] , double y [ ] )` |
| [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L194) | `double lmx_stroud_pyramid_unit_monomial_3d ( int alpha , int beta , int gamma )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L184) | `double lmx_stroud_pyramid_unit_o01_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L185) | `double lmx_stroud_pyramid_unit_o05_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L186) | `double lmx_stroud_pyramid_unit_o06_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L187) | `double lmx_stroud_pyramid_unit_o08_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L188) | `double lmx_stroud_pyramid_unit_o08b_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L189) | `double lmx_stroud_pyramid_unit_o09_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L190) | `double lmx_stroud_pyramid_unit_o13_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L191) | `double lmx_stroud_pyramid_unit_o18_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L192) | `double lmx_stroud_pyramid_unit_o27_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L193) | `double lmx_stroud_pyramid_unit_o48_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L195) | `double lmx_stroud_pyramid_unit_volume_3d ( void )` |
| [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L196) | `double lmx_stroud_pyramid_volume_3d ( double r , double h )` |
| [`math\integrate\lmx_stroud_qmdpt`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L197) | `double lmx_stroud_qmdpt ( double func ( int n , double x [ ] ) , int n , int nsub )` |
| [`math\integrate\lmx_stroud_qmult_1d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L198) | `double lmx_stroud_qmult_1d ( double func ( double x ) , double a , double b )` |
| [`math\integrate\lmx_stroud_qmult_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L199) | `double lmx_stroud_qmult_2d ( double func ( double x , double y ) , double a , double b , double fup ( double x ) , double flo ( double x ) )` |
| [`math\integrate\lmx_stroud_qmult_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L201) | `double lmx_stroud_qmult_3d ( double func ( double x , double y , double z ) , double a , double b , double fup1 ( double x ) , double flo1 ( double x ) , double fup2 ( double x , double y ) , double flo2 ( double x , double y ) )` |
| [`math\integrate\lmx_stroud_r8_asin`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L204) | `double lmx_stroud_r8_asin ( double s )` |
| [`math\integrate\lmx_stroud_r8_choose`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L205) | `double lmx_stroud_r8_choose ( int n , int k )` |
| [`math\integrate\lmx_stroud_r8_factorial`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L206) | `double lmx_stroud_r8_factorial ( int n )` |
| [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L207) | `double lmx_stroud_r8_hyper_2f1 ( double a , double b , double c , double x )` |
| [`math\integrate\lmx_stroud_r8_mop`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L208) | `double lmx_stroud_r8_mop ( int i )` |
| [`math\integrate\lmx_stroud_r8_psi`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L209) | `double lmx_stroud_r8_psi ( double xx )` |
| [`math\integrate\lmx_stroud_r8_swap`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L210) | `void lmx_stroud_r8_swap ( double * x , double * y )` |
| [`math\integrate\lmx_stroud_r8_swap3`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L211) | `void lmx_stroud_r8_swap3 ( double * x , double * y , double * z )` |
| [`math\integrate\lmx_stroud_r8_uniform_01`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L212) | `double lmx_stroud_r8_uniform_01 ( int * seed )` |
| [`math\integrate\lmx_stroud_r8ge_det`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L213) | `double lmx_stroud_r8ge_det ( int n , double a_lu [ ] , int pivot [ ] )` |
| [`math\integrate\lmx_stroud_r8ge_fa`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L214) | `int lmx_stroud_r8ge_fa ( int n , double a [ ] , int pivot [ ] )` |
| [`math\integrate\lmx_stroud_r8vec_dot_product`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L215) | `double lmx_stroud_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )` |
| [`math\integrate\lmx_stroud_r8vec_even_select`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L216) | `double lmx_stroud_r8vec_even_select ( int n , double xlo , double xhi , int ival )` |
| [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L217) | `int lmx_stroud_r8vec_mirror_next ( int n , double a [ ] )` |
| [`math\integrate\lmx_stroud_r8vec_print`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L218) | `void lmx_stroud_r8vec_print ( int n , double a [ ] , char * title )` |
| [`math\integrate\lmx_stroud_r8vec_zero`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L219) | `void lmx_stroud_r8vec_zero ( int n , double a [ ] )` |
| [`math\integrate\lmx_stroud_rectangle_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L220) | `double lmx_stroud_rectangle_3d ( double func ( double x , double y , double z ) , double a [ 3 ] , double b [ 3 ] )` |
| [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L222) | `double lmx_stroud_rectangle_sub_2d ( double func ( double x , double y ) , double xval [ 2 ] , double yval [ 2 ] , int nsub [ 2 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_rule_adjust`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L225) | `void lmx_stroud_rule_adjust ( double a , double b , double c , double d , int order , double x [ ] , double w [ ] )` |
| [`math\integrate\lmx_stroud_s_len_trim`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L227) | `int lmx_stroud_s_len_trim ( char * s )` |
| [`math\integrate\lmx_stroud_simplex_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L228) | `double lmx_stroud_simplex_nd ( double func ( int n , double x [ ] ) , int n , double v [ ] )` |
| [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L229) | `double lmx_stroud_simplex_unit_01_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L230) | `double lmx_stroud_simplex_unit_03_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L232) | `double lmx_stroud_simplex_unit_05_2_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L231) | `double lmx_stroud_simplex_unit_05_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L233) | `double lmx_stroud_simplex_unit_volume_nd ( int n )` |
| [`math\integrate\lmx_stroud_simplex_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L234) | `double lmx_stroud_simplex_volume_nd ( int n , double v [ ] )` |
| [`math\integrate\lmx_stroud_sin_power_int`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L235) | `double lmx_stroud_sin_power_int ( double a , double b , int n )` |
| [`math\integrate\lmx_stroud_sphere_05_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L236) | `double lmx_stroud_sphere_05_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )` |
| [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L238) | `double lmx_stroud_sphere_07_1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )` |
| [`math\integrate\lmx_stroud_sphere_area_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L240) | `double lmx_stroud_sphere_area_3d ( double r )` |
| [`math\integrate\lmx_stroud_sphere_area_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L241) | `double lmx_stroud_sphere_area_nd ( int n , double r )` |
| [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L242) | `double lmx_stroud_sphere_cap_area_2d ( double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L243) | `double lmx_stroud_sphere_cap_area_3d ( double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L244) | `double lmx_stroud_sphere_cap_area_nd ( int dim_num , double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L245) | `double lmx_stroud_sphere_cap_volume_2d ( double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L246) | `double lmx_stroud_sphere_cap_volume_3d ( double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L247) | `double lmx_stroud_sphere_cap_volume_nd ( int dim_num , double r , double h )` |
| [`math\integrate\lmx_stroud_sphere_k`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L248) | `double lmx_stroud_sphere_k ( int n )` |
| [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L249) | `double lmx_stroud_sphere_monomial_int_nd ( int n , double r , int e [ ] )` |
| [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L250) | `double lmx_stroud_sphere_shell_03_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L252) | `double lmx_stroud_sphere_shell_volume_nd ( int n , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L253) | `double lmx_stroud_sphere_unit_03_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L254) | `double lmx_stroud_sphere_unit_04_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L255) | `double lmx_stroud_sphere_unit_05_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L257) | `double lmx_stroud_sphere_unit_07_1_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L258) | `double lmx_stroud_sphere_unit_07_2_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L256) | `double lmx_stroud_sphere_unit_07_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L259) | `double lmx_stroud_sphere_unit_11_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L260) | `double lmx_stroud_sphere_unit_11_nd ( double func ( int n , double x [ ] ) , int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L261) | `double lmx_stroud_sphere_unit_14_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L262) | `double lmx_stroud_sphere_unit_15_3d ( double func ( double x , double y , double z ) )` |
| [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L263) | `double lmx_stroud_sphere_unit_area_3d ( void )` |
| [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L264) | `double lmx_stroud_sphere_unit_area_nd ( int n )` |
| [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L265) | `void lmx_stroud_sphere_unit_area_values ( int * n_data , int * n , double * area )` |
| [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L266) | `double lmx_stroud_sphere_unit_monomial_nd ( int n , int p [ ] )` |
| [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L267) | `double lmx_stroud_sphere_unit_volume_nd ( int dim_num )` |
| [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L268) | `void lmx_stroud_sphere_unit_volume_values ( int * n_data , int * n , double * volume )` |
| [`math\integrate\lmx_stroud_sphere_volume_2d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L269) | `double lmx_stroud_sphere_volume_2d ( double r )` |
| [`math\integrate\lmx_stroud_sphere_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L270) | `double lmx_stroud_sphere_volume_3d ( double r )` |
| [`math\integrate\lmx_stroud_sphere_volume_nd`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L271) | `double lmx_stroud_sphere_volume_nd ( int dim_num , double r )` |
| [`math\integrate\lmx_stroud_square_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L272) | `double lmx_stroud_square_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_square_unit_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L274) | `void lmx_stroud_square_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_square_unit_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L276) | `int lmx_stroud_square_unit_size ( int rule )` |
| [`math\integrate\lmx_stroud_square_unit_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L277) | `double lmx_stroud_square_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_subset_gray_next`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L279) | `void lmx_stroud_subset_gray_next ( int n , int a [ ] , int * more , int * ncard , int * iadd )` |
| [`math\integrate\lmx_stroud_tetra_07`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L280) | `double lmx_stroud_tetra_07 ( double func ( double x , double y , double z ) , double x [ ] , double y [ ] , double z [ ] )` |
| [`math\integrate\lmx_stroud_tetra_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L282) | `double lmx_stroud_tetra_sum ( double func ( double x , double y , double z ) , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_tetra_tproduct`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L285) | `double lmx_stroud_tetra_tproduct ( double func ( double x , double y , double z ) , int order , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )` |
| [`math\integrate\lmx_stroud_tetra_unit_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L288) | `void lmx_stroud_tetra_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_tetra_unit_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L287) | `int lmx_stroud_tetra_unit_size ( int rule )` |
| [`math\integrate\lmx_stroud_tetra_unit_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L290) | `double lmx_stroud_tetra_unit_sum ( double func ( double x , double y , double z ) , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_tetra_unit_volume`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L292) | `double lmx_stroud_tetra_unit_volume ( void )` |
| [`math\integrate\lmx_stroud_tetra_volume`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L293) | `double lmx_stroud_tetra_volume ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )` |
| [`math\integrate\lmx_stroud_torus_1`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L294) | `double lmx_stroud_torus_1 ( double func ( double x , double y , double z ) , double r1 , double r2 , int n )` |
| [`math\integrate\lmx_stroud_torus_14s`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L296) | `double lmx_stroud_torus_14s ( double func ( double x , double y , double z ) , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_5s2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L298) | `double lmx_stroud_torus_5s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_6s2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L300) | `double lmx_stroud_torus_6s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_area_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L302) | `double lmx_stroud_torus_area_3d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_square_14c`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L303) | `double lmx_stroud_torus_square_14c ( double func ( double x , double y , double z ) , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_square_5c2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L305) | `double lmx_stroud_torus_square_5c2 ( double func ( double x , double y , double z ) , double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_square_area_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L307) | `double lmx_stroud_torus_square_area_3d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L308) | `double lmx_stroud_torus_square_volume_3d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_torus_volume_3d`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L309) | `double lmx_stroud_torus_volume_3d ( double r1 , double r2 )` |
| [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L310) | `void lmx_stroud_triangle_rule_adjust ( double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] , double xtab2 [ ] , double ytab2 [ ] , double weight2 [ ] )` |
| [`math\integrate\lmx_stroud_triangle_sub`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L313) | `double lmx_stroud_triangle_sub ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ ] , int nsub , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L316) | `double lmx_stroud_triangle_sum ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L319) | `double lmx_stroud_triangle_sum_adjusted ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L321) | `void lmx_stroud_triangle_unit_product_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L323) | `int lmx_stroud_triangle_unit_product_size ( int rule )` |
| [`math\integrate\lmx_stroud_triangle_unit_set`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L324) | `void lmx_stroud_triangle_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_unit_size`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L326) | `int lmx_stroud_triangle_unit_size ( int rule )` |
| [`math\integrate\lmx_stroud_triangle_unit_sum`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L327) | `double lmx_stroud_triangle_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )` |
| [`math\integrate\lmx_stroud_triangle_unit_volume`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L329) | `double lmx_stroud_triangle_unit_volume ( void )` |
| [`math\integrate\lmx_stroud_triangle_volume`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L330) | `double lmx_stroud_triangle_volume ( double x [ 3 ] , double y [ 3 ] )` |
| [`math\integrate\lmx_stroud_tvec_even`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L331) | `double * lmx_stroud_tvec_even ( int nt )` |
| [`math\integrate\lmx_stroud_tvec_even2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L332) | `double * lmx_stroud_tvec_even2 ( int nt )` |
| [`math\integrate\lmx_stroud_tvec_even3`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L333) | `double * lmx_stroud_tvec_even3 ( int nt )` |
| [`math\integrate\lmx_stroud_tvec_even_bracket`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L334) | `double * lmx_stroud_tvec_even_bracket ( int nt , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L335) | `double * lmx_stroud_tvec_even_bracket2 ( int nt , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L336) | `double * lmx_stroud_tvec_even_bracket3 ( int nt , double theta1 , double theta2 )` |
| [`math\integrate\lmx_stroud_vec_lex_next`](../../third_party/lmx_c99_compact/include/lmx_stroud.h#L337) | `void lmx_stroud_vec_lex_next ( int dim_num , int base , int a [ ] , int * more )` |

[All operator groups](../operators.en.md)
