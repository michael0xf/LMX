/* Focused checks of the bundled numerical kernels, not an LMX runtime. */
#include <complex.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include "liquid.h"
#include "cminpack.h"
#include "keigen.h"

static int failures;
static void record(const char *name, int ok, double value) {
    printf("{\"case\":\"%s\",\"pass\":%s,\"value\":%.17g}\n",
           name, ok ? "true" : "false", value);
    failures += !ok;
}

static void gram_checks(void) {
    float complex a[4] = {1+I, 2, 3, 4-I}, h[4], t[4];
    float complex expected[4] = {11, 14-5*I, 14+5*I, 21};
    float error = 0;
    int i, status = matrixcf_transpose_mul(a, 2, 2, h);
    for (i=0; i<4; ++i) error = fmaxf(error, cabsf(h[i]-expected[i]));
    record("liquid_complex_float_gram_conjugates", status == 0 && error == 0, error);
    status = matrixcf_hermitian_mul(a, 2, 2, t);
    record("liquid_bilinear_gram_is_distinct", status == 0 && cabsf(t[0]-h[0]) > 1, crealf(t[0]));
    {
        double x = 1.0 + 0x1p-30, actual = 0, expected_double = x*x;
        status = matrix_transpose_mul(&x, 1, 1, &actual);
        record("liquid_double_gram_conjf_narrows_counterexample",
               status == 0 && actual == x && actual != expected_double,
               expected_double-actual);
    }
}

static void eigen_checks(void) {
    double a[9] = {4,1,2, 1,3,0, 2,0,2};
    double q[9], d[3], e[3], error = 0;
    int i,j,k,l;
    memcpy(q, a, sizeof a);
    ke_core_strq(3,q,d,e);
    for (i=0; i<3; ++i) for (j=0; j<3; ++j) {
        double reconstructed = 0;
        for (k=0; k<3; ++k) for (l=0; l<3; ++l) {
            double t = k == l ? d[k] : (l == k+1 ? e[k] : (k == l+1 ? e[l] : 0));
            reconstructed += q[3*i+k]*t*q[3*j+l];
        }
        error = fmax(error, fabs(reconstructed-a[3*i+j]));
    }
    record("klib_symmetric_tridiagonal_factors", error < 1e-12 && e[2] == 0, error);
    {
        double diag[9] = {2,0,0, 0,3,0, 0,0,1};
        int status;
        ke_core_strq(3,diag,d,e);
        status = ke_core_sstq(3,d,e,diag,0,1e-12,100);
        record("klib_values_only_order_counterexample", status == 0 && d[0] > d[1], d[0]);
        /* The proposed adapter sorts independently of the native output order. */
        for (i=1; i<3; ++i) {
            double value = d[i];
            for (j=i; j>0 && d[j-1]>value; --j) d[j] = d[j-1];
            d[j] = value;
        }
        record("klib_values_only_explicit_sort", d[0]==1 && d[1]==2 && d[2]==3, d[0]);
    }
}

static void regularized_ls(void) {
    /* A=diag(1,2) with one zero row; B=(2,4,3), D=diag(1,2).
       Unique minimizer is (1,1). Pivoting changes native column order. */
    double a[6] = {1,0,0, 0,2,0}, compact[6], q[9] = {0}, r[4] = {0};
    double rdiag[2], acnorm[2], wa[3], b[3] = {2,4,3};
    double diag[2] = {1,2}, qtb[2] = {0}, x[2], sdiag[2];
    int ipvt[2], i,j;
    memcpy(compact,a,sizeof a);
    qrfac(3,2,compact,3,1,ipvt,2,rdiag,acnorm,wa);
    for (j=0; j<2; ++j) for (i=0; i<=j; ++i)
        r[i+2*j] = i == j ? rdiag[j] : compact[i+3*j];
    memcpy(q,compact,sizeof compact);
    qform(3,2,q,3,wa);
    for (j=0; j<2; ++j) for (i=0; i<3; ++i) qtb[j] += q[i+3*j]*b[i];
    qrsolv(2,r,2,ipvt,diag,qtb,x,sdiag,wa);
    record("cminpack_diagonal_regularized_ls_pivoted",
           ipvt[0]==2 && fabs(x[0]-1)<1e-12 && fabs(x[1]-1)<1e-12,
           fmax(fabs(2*x[0]-2),fabs(8*x[1]-8)));
}

int main(void) {
    gram_checks(); eigen_checks(); regularized_ls();
    return failures != 0;
}
