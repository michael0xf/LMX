/* Lingvamyxa (LMX), not a file of LibBF: the values of the system TYPE `real` for the module Real, over lmx_libbf.c. The kernel makes no byte of a `real` (fable_pc, 24 December): the one
 * method that reads a numeral and the one that writes the text back are here.
 *
 * THE PROFILE, in this one place: IEEE binary floating of 113 significand bits and 15 bits of exponent, 16 bytes with the sign (binary128), the low eight bytes first. */
#ifndef LMX_REAL_C
#define LMX_REAL_C
#include "lmx_libbf.c"

#define LMX_REAL_PRECISION 113
#define LMX_REAL_EXPONENT_BITS 15
#define LMX_REAL_BIAS ((1 << (LMX_REAL_EXPONENT_BITS - 1)) - 1)
#define LMX_REAL_HIGH_FRACTION (LMX_REAL_PRECISION - 65)         /* bits of the fraction in the high word: 48 */
#define LMX_REAL_FLAGS ((bf_flags_t)BF_RNDN | BF_FLAG_SUBNORMAL | bf_set_exp_bits(LMX_REAL_EXPONENT_BITS))
/* the most bytes lmx_real_to_text writes, the closing zero among them: a sign, 36 digits, a point and the zeros before them, an exponent */
#define LMX_REAL_TEXT 64

typedef struct { uint64_t low, high; } lmx_real_words;

static void *lmx_real_alloc(void *opaque, void *ptr, size_t size)
{
    (void)opaque;
    if (!size) { free(ptr); return 0; }
    return realloc(ptr, size);
}

/* there is no value to give back: the program ends by words, never with a wrong number */
static void lmx_real_stop(const char *why)
{
    fprintf(stderr, "lmx: real: %s\n", why);
    abort();
}

/* bit `k` of the magnitude of a finite non-zero x, bit 0 worth 2^0; x = 0.1... * 2^expn, its top bit is bit expn-1 */
static int lmx_real_bit(const bf_t *x, slimb_t k)
{
    slimb_t pos = k - (x->expn - (slimb_t)(x->len * LIMB_BITS));
    if (pos < 0 || pos >= (slimb_t)(x->len * LIMB_BITS)) return 0;
    return (int)((x->tab[pos / LIMB_BITS] >> (pos % LIMB_BITS)) & 1);
}

/* x is already rounded to the format: only its bits are laid out */
static lmx_real_words lmx_real_pack(const bf_t *x)
{
    lmx_real_words q = { 0, 0 };
    uint64_t sign = (uint64_t)(x->sign != 0) << 63, field;
    uint64_t full = (uint64_t)(2 * LMX_REAL_BIAS + 1) << LMX_REAL_HIGH_FRACTION;
    slimb_t top, lowest, k;
    if (bf_is_nan(x)) { q.high = full | ((uint64_t)1 << (LMX_REAL_HIGH_FRACTION - 1)); return q; }
    if (bf_is_zero(x)) { q.high = sign; return q; }
    if (!bf_is_finite(x)) { q.high = sign | full; return q; }
    top = x->expn - 1;                                       /* the exponent of the 1.xxx form */
    if (top >= 1 - LMX_REAL_BIAS) { field = (uint64_t)(top + LMX_REAL_BIAS); lowest = top - (LMX_REAL_PRECISION - 1); }
    else { field = 0; lowest = 1 - LMX_REAL_BIAS - (LMX_REAL_PRECISION - 1); }
    for (k = 0; k < LMX_REAL_PRECISION - 1; k++)
        if (lmx_real_bit(x, lowest + k)) { if (k < 64) q.low |= (uint64_t)1 << k; else q.high |= (uint64_t)1 << (k - 64); }
    q.high |= sign | (field << LMX_REAL_HIGH_FRACTION);
    return q;
}

static void lmx_real_unpack(bf_t *x, lmx_real_words q)
{
    int negative = (int)(q.high >> 63);
    int field = (int)((q.high >> LMX_REAL_HIGH_FRACTION) & (2 * LMX_REAL_BIAS + 1));
    uint64_t high = q.high & (((uint64_t)1 << LMX_REAL_HIGH_FRACTION) - 1), low = q.low;
    bf_t part;
    if (field == 2 * LMX_REAL_BIAS + 1) { if (high | low) bf_set_nan(x); else bf_set_inf(x, negative); return; }
    if (field) high |= (uint64_t)1 << LMX_REAL_HIGH_FRACTION; else field = 1;
    bf_init(x->ctx, &part);
    bf_set_ui(x, high);
    bf_mul_2exp(x, 64, BF_PREC_INF, BF_RNDZ);
    bf_set_ui(&part, low);
    bf_add(x, x, &part, BF_PREC_INF, BF_RNDZ);
    bf_mul_2exp(x, field - LMX_REAL_BIAS - (LMX_REAL_PRECISION - 1), BF_PREC_INF, BF_RNDZ);
    x->sign = negative;                                      /* a zero keeps its sign */
    bf_delete(&part);
}

/* THE ONE READING of a numeral, the nearest of the format, ties to even. The spellings of LMX_grammar 1.3 after one minus: a whole number (decimal, `0x`, a leading 0 for octal), a
 * decimal fraction or exponent form, a hexadecimal floating number; no suffix. 0 where the text is no such number
 *
 * bf_atof rounds a subnormal wrong at exactly half (its flag does not reach the shortened precision): read past the format, toward zero, over the whole exponent range; where that lost
 * anything, say so by a bit far below (rounding to odd); then round once into the format */
static int lmx_real_read(bf_context_t *context, const char *text, lmx_real_words *words)
{
    bf_t x, sticky;
    const char *end = 0, *digits;
    int status, radix = 10, negative = text[0] == '-';
    digits = text + negative;
    if (!((digits[0] >= '0' && digits[0] <= '9') || (digits[0] == '.' && digits[1] >= '0' && digits[1] <= '9'))) return 0;
    if (digits[0] == '0' && (digits[1] == 'x' || digits[1] == 'X')) radix = 16;
    else if (digits[0] == '0' && digits[1] && !digits[strspn(digits, "0123456789")]) radix = 8;
    bf_init(context, &x);
    status = bf_atof(&x, digits, &end, radix, LMX_REAL_PRECISION + 17, (bf_flags_t)BF_RNDZ | BF_FLAG_EXT_EXP);
    if (status & BF_ST_MEM_ERROR) lmx_real_stop("no memory");
    if (!end || *end) { bf_delete(&x); return 0; }
    if ((status & BF_ST_INEXACT) && bf_is_finite(&x) && !bf_is_zero(&x)) {
        bf_init(context, &sticky);
        bf_set_si(&sticky, 1);
        bf_mul_2exp(&sticky, x.expn - (LMX_REAL_PRECISION + 20), BF_PREC_INF, BF_RNDZ);
        sticky.sign = x.sign;
        bf_add(&x, &x, &sticky, BF_PREC_INF, BF_RNDZ);
        bf_delete(&sticky);
    }
    x.sign = negative;
    bf_round(&x, LMX_REAL_PRECISION, LMX_REAL_FLAGS);
    *words = lmx_real_pack(&x);
    bf_delete(&x);
    return 1;
}

/* the value of a numeral the translator took, into the 16 bytes at cell */
static void lmx_real_from_text(void *cell, const char *text)
{
    bf_context_t context;
    lmx_real_words words;
    bf_context_init(&context, lmx_real_alloc, 0);
    if (!lmx_real_read(&context, text, &words)) lmx_real_stop("the text is no number");
    memcpy(cell, &words, sizeof words);
    bf_context_end(&context);
}

/* the fewest digits that read back as the same 16 bytes; `inf`, `-inf`, `nan` as C writes them. out has LMX_REAL_TEXT bytes at least; the length written */
static int lmx_real_to_text(const void *cell, char *out)
{
    bf_context_t context;
    lmx_real_words words;
    bf_t x;
    size_t length = 0;
    char *text = 0;
    memcpy(&words, cell, sizeof words);
    bf_context_init(&context, lmx_real_alloc, 0);
    bf_init(&context, &x);
    lmx_real_unpack(&x, words);
    if (bf_is_nan(&x)) strcpy(out, "nan");
    else if (!bf_is_finite(&x)) strcpy(out, x.sign ? "-inf" : "inf");
    else {
        text = bf_ftoa(&length, &x, 10, LMX_REAL_PRECISION, (bf_flags_t)BF_RNDN | BF_FTOA_FORMAT_FREE_MIN);
        if (!text) lmx_real_stop("no memory");
        if (length >= LMX_REAL_TEXT) lmx_real_stop("the text of a value is too long");
        memcpy(out, text, length + 1);
        free(text);
    }
    length = strlen(out);
    bf_delete(&x);
    bf_context_end(&context);
    return (int)length;
}
#endif
