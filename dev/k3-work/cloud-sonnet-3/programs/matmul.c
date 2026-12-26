/* matmul.c (cloud-sonnet-3): the pair of matmul.lm2 */
#include <stdint.h>
#include <stdio.h>

static void fill(double a[200][200], double b[200][200], size_t shift)
{
    for (size_t i = 0; i < 200; i++)
        for (size_t j = 0; j < 200; j++) {
            a[i][j] = (double)((i * j + shift) % 10);
            b[i][j] = (double)((i + j) % 10);
        }
}

static void mul(double a[200][200], double b[200][200], double c[200][200])
{
    for (size_t i = 0; i < 200; i++)
        for (size_t j = 0; j < 200; j++) {
            double s = 0.0;
            for (size_t k = 0; k < 200; k++)
                s += a[i][k] * b[k][j];
            c[i][j] = s;
        }
}

int main(void)
{
    static double a[200][200], b[200][200], c[200][200];
    double sum = 0.0;
    for (size_t round = 0; round < 400; round++) {
        fill(a, b, round);
        mul(a, b, c);
        for (size_t i = 0; i < 200; i++)
            for (size_t j = 0; j < 200; j++)
                sum += c[i][j];
    }
    printf("%.1f\n", sum);
    return 0;
}
