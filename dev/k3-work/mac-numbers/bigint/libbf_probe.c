/* mac-numbers, 24 December: libbf under TinyCC, the integer operations bigint needs, and one real. Expected output: libbf_probe.expected (computed by Python). */
#include <stdio.h>
#include <stdlib.h>
#include "libbf.h"
static void *bf_alloc(void *opaque, void *ptr, size_t size) { (void)opaque; if (!size) { free(ptr); return 0; } return realloc(ptr, size); }
static void show(const char *name, const bf_t *x) {
    size_t len; char *s = bf_ftoa(&len, x, 10, 0, BF_RNDZ | BF_FTOA_FORMAT_FRAC); printf("%s %s\n", name, s); free(s);
}
int main(void) {
    bf_context_t ctx; bf_t a, b, c, q, r;
    bf_context_init(&ctx, bf_alloc, 0);
    bf_init(&ctx, &a); bf_init(&ctx, &b); bf_init(&ctx, &c); bf_init(&ctx, &q); bf_init(&ctx, &r);
    printf("limb bits %d\n", (int)LIMB_BITS);
    bf_set_ui(&a, 1); bf_mul_2exp(&a, 100, BF_PREC_INF, BF_RNDZ);                     /* 2^100 */
    bf_atof(&b, "123456789012345678901234567890", NULL, 10, BF_PREC_INF, BF_RNDZ);
    bf_mul(&c, &a, &b, BF_PREC_INF, BF_RNDZ); show("product", &c);
    bf_sub(&c, &b, &a, BF_PREC_INF, BF_RNDZ); show("difference", &c);
    bf_set_si(&a, -7); bf_set_si(&b, 2);
    bf_divrem(&q, &r, &a, &b, BF_PREC_INF, BF_RNDZ, BF_RNDZ); show("quotient", &q); show("remainder", &r);   /* as C: -3 and -1 */
    bf_atof(&a, "340282366920938463463374607431768211457", NULL, 10, BF_PREC_INF, BF_RNDZ);
    bf_mul(&c, &a, &a, BF_PREC_INF, BF_RNDZ); show("square", &c);
    bf_set_ui(&a, 2);
    int st = bf_sqrt(&c, &a, 113, BF_RNDN);
    { size_t len; char *s = bf_ftoa(&len, &c, 10, 30, BF_RNDN | BF_FTOA_FORMAT_FIXED); printf("sqrt2 %s inexact %d\n", s, (st & BF_ST_INEXACT) != 0); free(s); }
    bf_delete(&a); bf_delete(&b); bf_delete(&c); bf_delete(&q); bf_delete(&r);
    bf_context_end(&ctx);
    return 0;
}
