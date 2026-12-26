/* the inner loop of Mul (400 rounds, 200^3) in three forms: as translated, in pieces, without the check. `again` is opaque, as the kernel's */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
extern int again(void);
typedef double M[200][200];
typedef struct { void *storage; } A;
#define E(x) (*(M *) (x)->storage)
#define W 12
#if FORM == 0
#define POLL if ((lm_work -= W) < 0) lm_work = again();
static __attribute__((noinline)) void mul(A *a, A *b, A *c) {
    int lm_work = 10000; size_t i = 0;
    while (i < 200U) { POLL size_t j = 0;
        while (j < 200U) { POLL double s = 0.0; size_t k = 0;
            while (k < 200U) { POLL s = s + E(a)[i][k] * E(b)[k][j]; k = k + 1U; }
            E(c)[i][j] = s; j = j + 1U; }
        i = i + 1U; }
}
#elif FORM == 1
#define POLL if ((lm_work -= W) < 0) lm_work = again();
static __attribute__((noinline)) void mul(A *a, A *b, A *c) {
    int lm_work = 10000; size_t i = 0;
    while (i < 200U) { POLL size_t j = 0;
        while (j < 200U) { POLL double s = 0.0; size_t k = 0;
            while (k < 200U) {
                size_t lm_end = 200U - k > (size_t) (10000 / W) ? k + 10000 / W : 200U, lm_from = k;
                while (k < lm_end) { s = s + E(a)[i][k] * E(b)[k][j]; k = k + 1U; }
                if ((lm_work -= (int) (lm_end - lm_from) * W) < 0) lm_work = again();
            }
            E(c)[i][j] = s; j = j + 1U; }
        i = i + 1U; }
}
#else
static __attribute__((noinline)) void mul(A *a, A *b, A *c) {
    size_t i = 0;
    while (i < 200U) { size_t j = 0;
        while (j < 200U) { double s = 0.0; size_t k = 0;
            while (k < 200U) { s = s + E(a)[i][k] * E(b)[k][j]; k = k + 1U; }
            E(c)[i][j] = s; j = j + 1U; }
        i = i + 1U; }
}
#endif
int main(void) {
    M *a = malloc(sizeof *a), *b = malloc(sizeof *b), *c = malloc(sizeof *c); double sum = 0; size_t r, i, j;
    for (r = 0; r < 100; r++) {
        for (i = 0; i < 200; i++) for (j = 0; j < 200; j++) { (*a)[i][j] = (double) ((i * j + r) % 10U); (*b)[i][j] = (double) ((i + j) % 10U); }
        { A da = { a }, db = { b }, dc = { c }; mul(&da, &db, &dc); }
        for (i = 0; i < 200; i++) for (j = 0; j < 200; j++) sum += (*c)[i][j];
    }
    printf("%.1f\n", sum); return 0;
}
