/* mac-numbers, 24 December: the probe before `real` (real/PAGE.md): LibBF reading a numeral into IEEE binary128 and writing its text, checked by probe128.py
 * against exact fractions. A line of stdin is a numeral; a line of stdout is its 32 hex digits, the shortest text LibBF writes for it, and the hex that text
 * reads back to. (bf_atof with the subnormal flag alone rounds half of a subnormal up, not to even: probe_read says how it is read.) Build: tcc -I<vendor/libbf> -o probe128 probe128.c   (also clang). */
#ifdef __TINYC__
static inline int probe_clz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 0x80000000u)) { x <<= 1; n++; } return n; }
static inline int probe_clzll(unsigned long long x) { int n = 0; if (!x) return 64; while (!(x & 0x8000000000000000ull)) { x <<= 1; n++; } return n; }
static inline int probe_ctz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 1u)) { x >>= 1; n++; } return n; }
#undef __builtin_clz
#undef __builtin_clzll
#undef __builtin_ctz
#define __builtin_clz probe_clz
#define __builtin_clzll probe_clzll
#define __builtin_ctz probe_ctz
#endif
#undef FALSE
#undef TRUE
#define FALSE 0
#define TRUE 1
#include "cutils.c"
#include "libbf.c"
#undef malloc
#undef free
#undef realloc

/* binary128: sign 1, exponent 15 (bias 16383), fraction 112; the value is two words, lo the low 64 bits */
typedef struct { uint64_t lo, hi; } quad;

#define QUAD_FLAGS ((bf_flags_t)BF_RNDN | BF_FLAG_SUBNORMAL | bf_set_exp_bits(15))

static void *probe_alloc(void *opaque, void *ptr, size_t size) { (void)opaque; if (!size) { free(ptr); return 0; } return realloc(ptr, size); }

/* bit `k` of the magnitude of a finite non-zero x, bit 0 worth 2^0; x = 0.1... * 2^expn, its top bit is bit expn-1 */
static int probe_bit(const bf_t *x, slimb_t k)
{
    slimb_t pos = k - (x->expn - (slimb_t)(x->len * LIMB_BITS));
    if (pos < 0 || pos >= (slimb_t)(x->len * LIMB_BITS)) return 0;
    return (int)((x->tab[pos / LIMB_BITS] >> (pos % LIMB_BITS)) & 1);
}

/* x is already rounded to the format (bf_round or bf_atof with QUAD_FLAGS): only its bits are laid out */
static quad probe_pack(const bf_t *x)
{
    quad q = { 0, 0 };
    uint64_t sign = (uint64_t)(x->sign != 0) << 63;
    slimb_t top, low, k;
    uint64_t exponent;
    if (bf_is_nan(x)) { q.hi = 0x7fff800000000000ull; return q; }
    if (bf_is_zero(x)) { q.hi = sign; return q; }
    if (!bf_is_finite(x)) { q.hi = sign | 0x7fff000000000000ull; return q; }
    top = x->expn - 1;                              /* the exponent of the 1.xxx form */
    if (top >= -16382) { exponent = (uint64_t)(top + 16383); low = top - 112; }
    else { exponent = 0; low = -16494; }
    for (k = 0; k < 112; k++)
        if (probe_bit(x, low + k)) { if (k < 64) q.lo |= (uint64_t)1 << k; else q.hi |= (uint64_t)1 << (k - 64); }
    q.hi |= sign | (exponent << 48);
    return q;
}

static void probe_unpack(bf_t *x, quad q)
{
    int negative = (int)(q.hi >> 63);
    int exponent = (int)((q.hi >> 48) & 0x7fff);
    uint64_t high = q.hi & 0x0000ffffffffffffull, low = q.lo;
    bf_t part;
    if (exponent == 0x7fff) { if (high | low) bf_set_nan(x); else bf_set_inf(x, negative); return; }
    if (exponent) high |= (uint64_t)1 << 48; else exponent = 1;
    bf_init(x->ctx, &part);
    bf_set_ui(x, high);
    bf_mul_2exp(x, 64, BF_PREC_INF, BF_RNDZ);
    bf_set_ui(&part, low);
    bf_add(x, x, &part, BF_PREC_INF, BF_RNDZ);
    bf_mul_2exp(x, exponent - 16383 - 112, BF_PREC_INF, BF_RNDZ);
    x->sign = negative;                             /* a zero keeps its sign */
    bf_delete(&part);
}

static quad probe_read(bf_context_t *context, const char *text)
{
    bf_t x, sticky;
    quad q;
    const char *end = 0;
    int status;
    bf_init(context, &x);
#ifdef PROBE_PLAIN_ATOF
    /* the fault shown: bf_atof with the format's own flags, as one would write it first; probe128.py then reports wrong reads at the halves of subnormals */
    (void)sticky; (void)status;
    bf_atof(&x, text, &end, 10, 113, QUAD_FLAGS);
    q = probe_pack(&x);
    bf_delete(&x);
    return q;
#endif
    /* bf_atof rounds a subnormal wrong at exactly half (its own flag does not reach the shortened precision): read past the format, toward zero, over the whole
     * exponent range; where that lost anything, say so by a bit far below (rounding to odd); then round once into the format */
    status = bf_atof(&x, text, &end, 10, 130, (bf_flags_t)BF_RNDZ | BF_FLAG_EXT_EXP);
    if ((status & BF_ST_INEXACT) && bf_is_finite(&x) && !bf_is_zero(&x)) {
        bf_init(context, &sticky);
        bf_set_si(&sticky, x.sign ? -1 : 1);
        bf_mul_2exp(&sticky, x.expn - 133, BF_PREC_INF, BF_RNDZ);
        bf_add(&x, &x, &sticky, BF_PREC_INF, BF_RNDZ);
        bf_delete(&sticky);
    }
    bf_round(&x, 113, QUAD_FLAGS);
    q = probe_pack(&x);
    bf_delete(&x);
    return q;
}

int main(void)
{
    static char line[1 << 16];
    bf_context_t context;
    bf_context_init(&context, probe_alloc, 0);
    while (fgets(line, sizeof line, stdin)) {
        bf_t x;
        quad q, again;
        size_t length;
        char *text;
        line[strcspn(line, "\r\n")] = 0;
        q = probe_read(&context, line);
        bf_init(&context, &x);
        probe_unpack(&x, q);
        text = bf_ftoa(&length, &x, 10, 113, (bf_flags_t)BF_RNDN | BF_FTOA_FORMAT_FREE_MIN);
        again = probe_read(&context, text);
        printf("%016llx%016llx %s %016llx%016llx\n", (unsigned long long)q.hi, (unsigned long long)q.lo, text, (unsigned long long)again.hi, (unsigned long long)again.lo);
        free(text);
        bf_delete(&x);
    }
    bf_context_end(&context);
    return 0;
}
