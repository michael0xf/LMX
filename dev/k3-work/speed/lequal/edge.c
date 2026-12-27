#include <stdio.h>
#include <stddef.h>
static long sum(int lo, int hi) { long s = 0; for (int i = lo; i <= hi; i++) s = s * 31L % 1000000007L + i; return s; }
int main(void) {
    printf("%ld\n%ld\n%ld\n", sum(5, 4), sum(5, 5), sum(-7, 9));
    for (int k = 0; k < 3; k++) printf("%ld\n%ld\n", sum(0, 908 + k), sum(0, 1817 + k));
    printf("%ld\n", sum(0, 5000000));
    long n = 0; for (size_t u = 4294967290U; u <= 4294967295U; u++) n++;
    printf("%ld\n", n);
    int data[10]; for (size_t j = 0; j <= 9U; j++) data[j] = (int)(j * j);
    printf("%d\n", data[9]);
    return 0;
}
