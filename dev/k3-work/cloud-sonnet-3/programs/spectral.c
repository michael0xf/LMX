/* spectral.c (cloud-sonnet-3): the pair of spectral.lm2 */
#include <stdio.h>
#include <math.h>

static double a(size_t i, size_t j)
{
    size_t ij = i + j;
    return 1.0 / (double)(ij * (ij + 1) / 2 + i + 1);
}

static void av(const double *x, double *y, size_t n)
{
    for (size_t i = 0; i < n; i++) {
        double s = 0.0;
        for (size_t j = 0; j < n; j++)
            s += a(i, j) * x[j];
        y[i] = s;
    }
}

static void atv(const double *x, double *y, size_t n)
{
    for (size_t i = 0; i < n; i++) {
        double s = 0.0;
        for (size_t j = 0; j < n; j++)
            s += a(j, i) * x[j];
        y[i] = s;
    }
}

static void atav(const double *x, double *y, double *t, size_t n)
{
    av(x, t, n);
    atv(t, y, n);
}

int main(void)
{
    static double u[2000], v[2000], t[2000];
    for (size_t i = 0; i < 2000; i++)
        u[i] = 1.0;
    for (int step = 0; step < 40; step++) {
        atav(u, v, t, 2000);
        atav(v, u, t, 2000);
    }
    double vbv = 0.0, vv = 0.0;
    for (size_t i = 0; i < 2000; i++) {
        vbv += u[i] * v[i];
        vv += v[i] * v[i];
    }
    printf("%.9f\n", sqrt(vbv / vv));
    return 0;
}
