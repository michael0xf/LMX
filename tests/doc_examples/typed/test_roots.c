#include "roots.h"
#include <stdio.h>

#define CHECK(condition) do { \
    if (!(condition)) { \
        fprintf(stderr, "line %d: %s\n", __LINE__, #condition); \
        return 1; \
    } \
} while (0)

static int match_pair(double complex x, double complex y,
                      double complex r, double complex s, double tol)
{
    return (cabs(x - r) <= tol && cabs(y - s) <= tol) ||
           (cabs(x - s) <= tol && cabs(y - r) <= tol);
}

/* Fixed sequence across C libraries. The coordinates lie in [-2, 2). */
static double coordinate(void)
{
    static uint32_t seed = 1;
    seed = 1664525u * seed + 1013904223u;
    return (seed >> 8) / 4194304.0 - 2.0;
}

static int check_known_roots(void)
{
    for (unsigned n = 2; n <= 8; ++n) {
        for (unsigned sample = 0; sample < 128; ++sample) {
            double complex known[8], actual[8], p[9] = {1};
            for (unsigned k = 0; k < n; ++k) {
                const double re = coordinate();
                known[k] = re + I * coordinate();
                /* Multiply by (x - known[k]) in ascending coefficient order. */
                for (unsigned j = k + 1; j > 0; --j)
                    p[j] = p[j - 1] - known[k] * p[j];
                p[0] *= -known[k];
            }
            CHECK(lmx_polyc_findroots_durandkerner(p, n + 1, actual) == 0);
            for (unsigned k = 0; k < n; ++k) {
                unsigned j = k;
                while (j < n && !(cabs(actual[j] - known[k]) < 1e-7))
                    ++j;
                CHECK(j < n);
                actual[j] = actual[k]; /* Consume this match exactly once. */
            }
        }
    }
    return 0;
}

int main(void)
{
    double complex z[8];
    float complex w[3];
    double quadratic[] = {2, 0, 2}; /* 2 x^2 + 2 */
    CHECK(lmx_poly_findroots_durandkerner(quadratic, 3, z) == 0);
    CHECK(match_pair(z[0], z[1], I, -I, 1e-12));
    CHECK(quadratic[0] == 2 && quadratic[2] == 2);

    float real[] = {6, -5, 1};
    CHECK(lmx_polyf_findroots_durandkerner(real, 3, w) == 0);
    CHECK(match_pair(w[0], w[1], 2, 3, 1e-5));

    /* (x - i)(x - (2+i)) = x^2 - (2+2i)x + (2i-1) */
    double complex c[] = {-1 + 2*I, -2 - 2*I, 1};
    CHECK(lmx_polyc_findroots_durandkerner(c, 3, z) == 0);
    CHECK(match_pair(z[0], z[1], I, 2 + I, 1e-12));

    /* The same polynomial multiplied by i. */
    float complex f[] = {-2 - I, 2 - 2*I, I};
    CHECK(lmx_polycf_findroots_durandkerner(f, 3, w) == 0);
    CHECK(match_pair(w[0], w[1], I, 2 + I, 1e-5));

    double linear[] = {-12, 3};
    CHECK(lmx_poly_findroots_durandkerner(linear, 2, z) == 0 && z[0] == 4);
    double zeros[] = {0, 0, 0, 1};
    CHECK(lmx_poly_findroots_durandkerner(zeros, 4, z) == 0);
    CHECK(z[0] == 0 && z[1] == 0 && z[2] == 0);
    double mixed[] = {0, 0, -1, 0, 1};
    CHECK(lmx_poly_findroots_durandkerner(mixed, 5, z) == 0);
    CHECK(z[0] == 0 && z[1] == 0 && match_pair(z[2], z[3], -1, 1, 1e-12));

    double cubic[] = {-6, 11, -6, 1};
    CHECK(lmx_poly_findroots_durandkerner(cubic, 4, z) == 0);
    for (int k = 1; k <= 3; ++k)
        CHECK(cabs(z[0]-k) < 1e-11 || cabs(z[1]-k) < 1e-11 || cabs(z[2]-k) < 1e-11);
    double unit[] = {-1, 0, 0, 0, 0, 0, 0, 0, 1};
    CHECK(lmx_poly_findroots_durandkerner(unit, 9, z) == 0);
    for (int k = 0; k < 8; ++k) {
        CHECK(cabs(cpow(z[k], 8) - 1.0) < 1e-11);
        for (int j = 0; j < k; ++j)
            CHECK(cabs(z[k] - z[j]) > 0.7);
    }
    double tiny[] = {-1e-200, 0, 1};
    CHECK(lmx_poly_findroots_durandkerner(tiny, 3, z) == 0);
    CHECK(match_pair(z[0], z[1], 1e-100, -1e-100, 1e-111));

    double invalid[] = {1, 2, 0};
    double nan[] = {NAN, 0, 1};
    double complex inf[] = {1, 1 + INFINITY*I};
    float overflow[] = {FLT_MAX, FLT_MIN};
    float underflow[] = {FLT_MIN, FLT_MAX};
    double subnormal[] = {-nextafter(0.0, 1.0), 0, 1};
    z[0] = 17; z[1] = -23; w[0] = 13;
    CHECK(lmx_poly_findroots_durandkerner(NULL, 3, z) != 0);
    CHECK(lmx_poly_findroots_durandkerner(quadratic, 0, z) != 0);
    CHECK(lmx_poly_findroots_durandkerner(quadratic, 1, z) != 0);
    CHECK(lmx_poly_findroots_durandkerner(quadratic, 3, NULL) != 0);
    CHECK(lmx_poly_findroots_durandkerner(invalid, 3, z) != 0);
    CHECK(lmx_poly_findroots_durandkerner(nan, 3, z) != 0);
    CHECK(lmx_polyc_findroots_durandkerner(inf, 2, z) != 0);
    CHECK(lmx_polyf_findroots_durandkerner(overflow, 2, w) == LMX_DK_RANGE);
    CHECK(lmx_polyf_findroots_durandkerner(underflow, 2, w) == LMX_DK_RANGE);
    if (fpclassify(subnormal[0]) == FP_SUBNORMAL)
        CHECK(lmx_poly_findroots_durandkerner(subnormal, 3, z) == LMX_DK_RANGE);
    CHECK(z[0] == 17 && z[1] == -23 && w[0] == 13);

    CHECK(check_known_roots() == 0);
    puts("Durand-Kerner: four C99 entry points and 896 known-root cases passed");
    return 0;
}
