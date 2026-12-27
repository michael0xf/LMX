#include <stdio.h>
static int steps(unsigned long x) { int k = 0; while (x > 1UL) { if (x % 2UL == 0UL) x /= 2UL; else x = 3UL * x + 1UL; k++; } return k; }
static int find(int limit, int want) { int i = 0, s = 0; while (i != limit) { s = (s + i * 7) % 1009; if (s == want) return i; i += 2; } return -1; }
int main(void) {
    printf("%d %d %d\n", steps(1UL), steps(27UL), steps(97UL));
    long t = 0; for (unsigned long q = 1; q < 200000UL; q++) t += steps(q);
    printf("%ld\n", t);
    printf("%d %d %d\n", find(0, 5), find(100, 7), find(2000000, 1008));
    int a = 0, b = 100000; while (a < b && a != 7) a++;
    printf("%d\n", a);
    int d = 0; while (d != 9999999) d++;
    printf("%d\n", d);
    return 0;
}
