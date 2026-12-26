/* mandel.c (cloud-sonnet-3): the pair of mandel.lm2 */
#include <stdio.h>

static int point(double cr, double ci, int limit)
{
    double x = 0.0, y = 0.0;
    int n = 0;
    while (n < limit && x * x + y * y <= 4.0) {
        double t = x * x - y * y + cr;
        y = 2.0 * x * y + ci;
        x = t;
        n++;
    }
    return n;
}

int main(void)
{
    long sum = 0;
    for (int row = 0; row < 2200; row++) {
        double ci = -1.2 + 2.4 * (double)row / 2200.0;
        for (int col = 0; col < 3000; col++) {
            double cr = -2.0 + 3.0 * (double)col / 3000.0;
            sum += (long)point(cr, ci, 200);
        }
    }
    printf("%ld\n", sum);
    return 0;
}
