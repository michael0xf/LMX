/* Lingvamyxa (LMX), not a file of LibBF: one translation unit of the two files of the library that bigint needs, as lmx_decquad.c is for decNumber, so that the
 * module BigInt names it once by include:, and the few functions between the two forms. The library's own files are untouched.
 *
 * A value of LMX is `count` words of uint32_t: word 0 the sign (0 or 1), then the magnitude, least significant first, with no leading zero word; zero is {0}.
 * Every operation makes its result in a block of malloc (the caller copies it into an Array of the arena and frees it); nothing of LibBF outlives the call. */

/* TinyCC on Linux and Windows has no GCC bit counts (haiku, dev/k3-work/haiku/libbf/RESULT.md): the three under names of this file */
#ifdef __TINYC__
static inline int lmx_bigint_clz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 0x80000000u)) { x <<= 1; n++; } return n; }
static inline int lmx_bigint_clzll(unsigned long long x) { int n = 0; if (!x) return 64; while (!(x & 0x8000000000000000ull)) { x <<= 1; n++; } return n; }
static inline int lmx_bigint_ctz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 1u)) { x >>= 1; n++; } return n; }
#undef __builtin_clz
#undef __builtin_clzll
#undef __builtin_ctz
#define __builtin_clz lmx_bigint_clz
#define __builtin_clzll lmx_bigint_clzll
#define __builtin_ctz lmx_bigint_ctz
#endif

/* cutils.h declares FALSE and TRUE as an enum where no macro of the names stands; a header of the system may have declared them already */
#undef FALSE
#undef TRUE
#define FALSE 0
#define TRUE 1
/* a program may hold sljitLir.c before this file, whose backends leave macros of short names that LibBF uses for its own: `B` (ARM, MIPS, LoongArch), `T`
 * (MIPS), `flags` (RISC-V). They are set aside here and given back below */
#pragma push_macro("B")
#pragma push_macro("T")
#pragma push_macro("flags")
#undef B
#undef T
#undef flags
#include "cutils.c"
#include "libbf.c"
#pragma pop_macro("B")
#pragma pop_macro("T")
#pragma pop_macro("flags")
/* libbf.c forbids the three by macros, so that all of its memory goes through the context's callback; the callback and the results below are those three */
#undef malloc
#undef free
#undef realloc

static void *lmx_bigint_alloc(void *opaque, void *ptr, size_t size)
{
    (void)opaque;
    if (!size) { free(ptr); return 0; }
    return realloc(ptr, size);
}

/* there is no value to give back: the program ends by words, never with a wrong number */
static void lmx_bigint_stop(const char *why)
{
    fprintf(stderr, "lmx: bigint: %s\n", why);
    abort();
}

static void lmx_bigint_in(bf_t *r, const uint32_t *v, size_t count)
{
    size_t n = count - 1, per = LIMB_BITS / 32, len = (n + per - 1) / per, i, k;
    if (!n) { bf_set_ui(r, 0); r->sign = 0; return; }
    if (bf_resize(r, len)) lmx_bigint_stop("no memory");
    for (i = 0; i < len; i++) {
        limb_t limb = 0;
        for (k = 0; k < per && i * per + k < n; k++) limb |= (limb_t)v[1 + i * per + k] << (32 * k);
        r->tab[i] = limb;
    }
    r->expn = (slimb_t)(len * LIMB_BITS);
    r->sign = (int)v[0];
    if (bf_normalize_and_round(r, BF_PREC_INF, BF_RNDZ) & BF_ST_MEM_ERROR) lmx_bigint_stop("no memory");
}

static size_t lmx_bigint_out(const bf_t *r, uint32_t **out)
{
    size_t n = 0, i;
    uint32_t *words;
    slimb_t base;
    if (bf_is_nan(r) || !bf_is_finite(r)) lmx_bigint_stop("no memory");
    if (!bf_is_zero(r)) n = (size_t)((r->expn + 31) / 32);
    words = malloc((n + 1) * sizeof *words);
    if (!words) lmx_bigint_stop("no memory");
    words[0] = n ? (uint32_t)r->sign : 0;
    base = r->expn - (slimb_t)(r->len * LIMB_BITS);
    for (i = 0; i < n; i++) words[1 + i] = (uint32_t)get_bits(r->tab, r->len, (slimb_t)(i * 32) - base);
    *out = words;
    return n + 1;
}

/* op: 0 `+`, 1 `-`, 2 `*`, 3 `/`, 4 `%` (both toward zero, as C) */
static size_t lmx_bigint_apply(int op, const uint32_t *a, size_t a_count, const uint32_t *b, size_t b_count, uint32_t **out)
{
    bf_context_t context;
    bf_t x, y, z, rest;
    int status = 0;
    size_t count;
    if ((op == 3 || op == 4) && b_count == 1) lmx_bigint_stop("division by zero");
    bf_context_init(&context, lmx_bigint_alloc, 0);
    bf_init(&context, &x); bf_init(&context, &y); bf_init(&context, &z); bf_init(&context, &rest);
    lmx_bigint_in(&x, a, a_count);
    lmx_bigint_in(&y, b, b_count);
    if (op == 0) status = bf_add(&z, &x, &y, BF_PREC_INF, BF_RNDZ);
    else if (op == 1) status = bf_sub(&z, &x, &y, BF_PREC_INF, BF_RNDZ);
    else if (op == 2) status = bf_mul(&z, &x, &y, BF_PREC_INF, BF_RNDZ);
    else status = bf_divrem(&z, &rest, &x, &y, BF_PREC_INF, BF_RNDZ, BF_RNDZ);
    if (status & BF_ST_MEM_ERROR) lmx_bigint_stop("no memory");
    count = lmx_bigint_out(op == 4 ? &rest : &z, out);
    bf_delete(&x); bf_delete(&y); bf_delete(&z); bf_delete(&rest);
    bf_context_end(&context);
    return count;
}

/* a ** n with an int n, by the rule of `int ** int` (libraries/numbers/power.lm2): a negative n is 1 / a ** -n */
static size_t lmx_bigint_power(const uint32_t *a, size_t a_count, int n, uint32_t **out)
{
    bf_context_t context;
    bf_t factor, product, one, quotient, rest;
    unsigned int left = n < 0 ? 0U - (unsigned int)n : (unsigned int)n;
    int status = 0;
    size_t count;
    bf_context_init(&context, lmx_bigint_alloc, 0);
    bf_init(&context, &factor); bf_init(&context, &product); bf_init(&context, &one); bf_init(&context, &quotient); bf_init(&context, &rest);
    lmx_bigint_in(&factor, a, a_count);
    status |= bf_set_ui(&product, 1);
    while (left) {
        if (left & 1U) status |= bf_mul(&product, &product, &factor, BF_PREC_INF, BF_RNDZ);
        left >>= 1;
        if (left) status |= bf_mul(&factor, &factor, &factor, BF_PREC_INF, BF_RNDZ);
        if (status & BF_ST_MEM_ERROR) lmx_bigint_stop("no memory");
    }
    if (n < 0) {
        if (bf_is_zero(&product)) lmx_bigint_stop("division by zero");
        status |= bf_set_ui(&one, 1);
        status |= bf_divrem(&quotient, &rest, &one, &product, BF_PREC_INF, BF_RNDZ, BF_RNDZ);
    }
    if (status & BF_ST_MEM_ERROR) lmx_bigint_stop("no memory");
    count = lmx_bigint_out(n < 0 ? &quotient : &product, out);
    bf_delete(&factor); bf_delete(&product); bf_delete(&one); bf_delete(&quotient); bf_delete(&rest);
    bf_context_end(&context);
    return count;
}

/* -1, 0, 1: the signs, then the lengths, then the words from the top; no LibBF */
static int lmx_bigint_compare(const uint32_t *a, size_t a_count, const uint32_t *b, size_t b_count)
{
    int order = 0;
    size_t i;
    if (a[0] != b[0]) return a[0] ? -1 : 1;
    if (a_count != b_count) order = a_count < b_count ? -1 : 1;
    else for (i = a_count; i-- > 1 && !order; ) if (a[i] != b[i]) order = a[i] < b[i] ? -1 : 1;
    return a[0] ? -order : order;
}

static size_t lmx_bigint_negate(const uint32_t *a, size_t a_count, uint32_t **out)
{
    uint32_t *words = malloc(a_count * sizeof *words);
    if (!words) lmx_bigint_stop("no memory");
    memcpy(words, a, a_count * sizeof *words);
    words[0] = a_count > 1 ? !a[0] : 0;
    *out = words;
    return a_count;
}

/* a machine integer of any TYPE, by its sign and magnitude: exact */
static size_t lmx_bigint_from_magnitude(int negative, unsigned long long magnitude, uint32_t **out)
{
    uint32_t *words = malloc(3 * sizeof *words);
    size_t count = 1;
    if (!words) lmx_bigint_stop("no memory");
    words[0] = negative && magnitude;
    while (magnitude) { words[count++] = (uint32_t)magnitude; magnitude >>= 32; }
    *out = words;
    return count;
}
