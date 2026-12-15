#ifndef LMX_POLY_DURAND_KERNER_H
#define LMX_POLY_DURAND_KERNER_H

#include <complex.h>
#include <float.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

/* P(x) = coefficients[0] + ... + coefficients[count - 1] x^(count - 1).
 * On success, write count - 1 roots in unspecified order. On failure, leave
 * the output untouched. Multiple or tightly clustered roots may not converge. */
enum { LMX_DK_INVALID = 1, LMX_DK_MEMORY, LMX_DK_RANGE, LMX_DK_NO_CONVERGENCE };

static inline int lmx_dk_finite(double complex z)
{
    return isfinite(creal(z)) && isfinite(cimag(z));
}

/* a, roots and next refer to disjoint portions of the caller's workspace. */
static inline int lmx_dk_solve(double complex *a, size_t n,
                               double complex *roots, double complex *next)
{
    if (a[n] == 0.0)
        return LMX_DK_INVALID;
    while (n && a[0] == 0.0) {
        *roots++ = 0.0;
        ++a;
        --n;
    }
    if (!n)
        return 0;

    /* Normalize the leading coefficient. Estimate a root scale from the
     * remaining coefficients to avoid starting too far from small roots. */
    double radius = 0.0;
    for (size_t k = 0; k < n; ++k) {
        const double complex term = a[k] / a[n];
        if (!lmx_dk_finite(term) || (term == 0.0 && a[k] != 0.0))
            return LMX_DK_RANGE;
        a[k] = term;
        radius = fmax(radius, pow(cabs(term), 1.0 / (double)(n - k)));
    }
    if (n == 1) {
        roots[0] = -a[0];
        return 0;
    }
    if (!isfinite(radius) || radius == 0.0)
        return LMX_DK_RANGE;

    /* Offset the initial angles and vary the radii slightly to break
     * symmetric starting configurations, including for real polynomials. */
    const double turn = 2.0 * acos(-1.0);
    for (size_t i = 0; i < n; ++i) {
        double t = ((double)i + 0.125) / (double)n;
        roots[i] = (radius * (1.0 + 0.1 * t)) * cexp(_Complex_I * (turn * t));
        if (!lmx_dk_finite(roots[i]))
            return LMX_DK_RANGE;
    }

    for (unsigned iteration = 0; iteration < 512; ++iteration) {
        int settled = 1;
        for (size_t i = 0; i < n; ++i) {
            const double complex z = roots[i];
            const double magnitude = cabs(z);
            double complex p = 1.0, product = 1.0;
            double bound = 1.0;
            /* Horner's rule for P(z) and sum |a[k]| |z|^k. */
            for (size_t k = n; k > 0; --k) {
                p = p * z + a[k - 1];
                bound = bound * magnitude + cabs(a[k - 1]);
            }
            for (size_t j = 0; j < n; ++j)
                if (i != j)
                    product *= z - roots[j];
            if (!lmx_dk_finite(product) || !lmx_dk_finite(p) || !isnormal(bound))
                return LMX_DK_RANGE;
            if (product == 0.0)
                return LMX_DK_NO_CONVERGENCE;
            const double complex correction = p / product;
            next[i] = z - correction;
            if (!lmx_dk_finite(next[i]))
                return LMX_DK_RANGE;
            if (cabs(p) > 32.0 * DBL_EPSILON * (double)n * bound ||
                cabs(correction) > sqrt(DBL_EPSILON) * magnitude)
                settled = 0;
        }
        /* All corrections use the same generation. Return only roots whose
         * residuals were tested, without applying an unchecked final step. */
        if (settled)
            return 0;
        for (size_t i = 0; i < n; ++i)
            roots[i] = next[i];
    }
    return LMX_DK_NO_CONVERGENCE;
}

/* Conversion at the edges only. Allocate once, without variable-length
 * arrays, and check the target precision before publishing any result. */
#define LMX_DK_ADAPTER(NAME, INPUT, OUTPUT, LIMIT)                             \
static inline int NAME(INPUT *coefficients, unsigned int count, OUTPUT *roots) \
{                                                                             \
    const size_t length = count;                                              \
    if (!coefficients || !roots || length < 2 || length != count)             \
        return LMX_DK_INVALID;                                                \
    if (length > SIZE_MAX / (3 * sizeof(double complex)))                     \
        return LMX_DK_MEMORY;                                                 \
    double complex *a = malloc(3 * length * sizeof(*a));                       \
    if (!a)                                                                   \
        return LMX_DK_MEMORY;                                                 \
    double complex *values = a + length;                                      \
    int status = 0;                                                           \
    for (size_t i = 0; i < length; ++i) {                                     \
        a[i] = coefficients[i];                                               \
        if (!lmx_dk_finite(a[i])) {                                           \
            status = LMX_DK_INVALID;                                          \
            break;                                                            \
        }                                                                     \
    }                                                                         \
    if (!status)                                                              \
        status = lmx_dk_solve(a, length - 1, values, values + length);          \
    for (size_t i = 0; !status && i < length - 1; ++i)                        \
        if (fabs(creal(values[i])) > (LIMIT) || fabs(cimag(values[i])) > (LIMIT) || \
            (values[i] != 0.0 && (OUTPUT)values[i] == 0.0))                   \
            status = LMX_DK_RANGE;                                            \
    for (size_t i = 0; !status && i < length - 1; ++i)                        \
        roots[i] = (OUTPUT)values[i];                                         \
    free(a);                                                                  \
    return status;                                                            \
}

LMX_DK_ADAPTER(lmx_poly_findroots_durandkerner, double, double complex, DBL_MAX)
LMX_DK_ADAPTER(lmx_polyf_findroots_durandkerner, float, float complex, FLT_MAX)
LMX_DK_ADAPTER(lmx_polyc_findroots_durandkerner, double complex, double complex, DBL_MAX)
LMX_DK_ADAPTER(lmx_polycf_findroots_durandkerner, float complex, float complex, FLT_MAX)
#undef LMX_DK_ADAPTER

#endif
