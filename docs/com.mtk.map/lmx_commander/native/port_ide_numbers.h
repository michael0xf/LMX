#ifndef NC_PORT_IDE_NUMBERS_H
#define NC_PORT_IDE_NUMBERS_H
/* Number cells at the boundary with the interpreter. "seen" must have
   exactly the observed type. A proposed value has its own literal type:
   only the owner of the place performs the assignment conversion. */
#include <stddef.h>
#include <stdint.h>
#include <limits.h>
#include <float.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <locale.h>
#include <errno.h>
#include <wchar.h>

/* System names in kernel/types.lm2. Keep the C alignment of every cell. */
#define NC_NUM_TYPES(X) \
    X(char, char, CHAR_MIN) X(schar, signed char, SCHAR_MIN) X(uchar, unsigned char, 0) \
    X(short, short, SHRT_MIN) X(ushort, unsigned short, 0) \
    X(int, int, INT_MIN) X(uint, unsigned int, 0) \
    X(long, long, LONG_MIN) X(ulong, unsigned long, 0) \
    X(longlong, long long, LLONG_MIN) X(ulonglong, unsigned long long, 0) \
    X(size_t, size_t, 0) X(ptrdiff_t, ptrdiff_t, PTRDIFF_MIN) \
    X(intptr_t, intptr_t, INTPTR_MIN) X(uintptr_t, uintptr_t, 0) \
    X(wchar_t, wchar_t, WCHAR_MIN) \
    X(int8_t, int8_t, INT8_MIN) X(uint8_t, uint8_t, 0) \
    X(int16_t, int16_t, INT16_MIN) X(uint16_t, uint16_t, 0) \
    X(int32_t, int32_t, INT32_MIN) X(uint32_t, uint32_t, 0) \
    X(int64_t, int64_t, INT64_MIN) X(uint64_t, uint64_t, 0)

typedef struct {
    const char *kind;
    union {
#define NC_NUM_CELL(name, T, low) T v_##name;
        NC_NUM_TYPES(NC_NUM_CELL)
#undef NC_NUM_CELL
        float f;
        double d;
        long double ld;
    } value;
    unsigned long long magnitude;
    int negative, floating;
    long double real;
} NcEditNumber;

static inline const char *nc_num_kind(NcEditNumber *n) { return n->kind; }
static inline void *nc_num_data(NcEditNumber *n) { return &n->value; }

static int nc_num_integer(NcEditNumber *out, const char *kind, unsigned long long m, int neg) {
    if (!kind || !*kind) {
        if (m <= (unsigned long long)INT_MAX + neg) kind = "int";
        else if (neg || m <= LLONG_MAX) kind = "longlong";
        else kind = "ulonglong";
    }
    if (!strcmp(kind, "byte")) kind = "uchar";
    if (!strcmp(kind, "sbyte")) kind = "schar";
    if (!strcmp(kind, "ssize_t")) kind = "ptrdiff_t";
    out->magnitude = m;
    out->negative = neg && m;
    out->real = neg ? -(long double)m : (long double)m;
#define NC_NUM_STORE(name, T, low) \
    if (!strcmp(kind, #name)) { \
        unsigned long long mask = ULLONG_MAX >> ((sizeof(unsigned long long)-sizeof(T))*CHAR_BIT); \
        unsigned long long maximum = (low) ? mask >> 1 : mask; \
        if (out->negative && !(low)) return 0; \
        if (m > maximum + (unsigned)out->negative) return 0; \
        out->kind = #name; \
        if (out->negative) out->value.v_##name = (T)(-1LL - (long long)(m-1)); \
        else out->value.v_##name = (T)m; \
        return 1; \
    }
    NC_NUM_TYPES(NC_NUM_STORE)
#undef NC_NUM_STORE
    return 0;
}
#undef NC_NUM_TYPES

/* The Writer prints non-ASCII char bytes as three octal digits. */
static int nc_num_char(const char *s, NcEditNumber *out) {
    unsigned code;
    if (*s++ != '\'' || !*s) return 0;
    if (*s != '\\') {
        code = (unsigned char)*s++;
        if (code == '\'' || code < 32 || code > 126) return 0;
    } else {
        const char *escapes = "abfnrtv\\'\"?";
        const char *found;
        ++s;
        if (!*s) return 0;
        found = strchr(escapes, *s);
        if (found) {
            code = (unsigned char)"\a\b\f\n\r\t\v\\'\"?"[found - escapes];
            ++s;
        } else {
            int base = 8, digits = 0;
            if (*s == 'x') { ++s; base = 16; }
            code = 0;
            while (*s && *s != '\'') {
                int c = *s++;
                int digit = c >= '0' && c <= '9' ? c - '0' :
                    c >= 'a' && c <= 'f' ? c - 'a' + 10 :
                    c >= 'A' && c <= 'F' ? c - 'A' + 10 : 16;
                if (digit >= base || ++digits > 3) return 0;
                code = code * base + digit;
            }
            if (!digits || code > UCHAR_MAX) return 0;
        }
    }
    if (*s != '\'' || s[1]) return 0;
    int value = (char)(unsigned char)code;
    return nc_num_integer(out, "char", (unsigned)(value < 0 ? -value : value), value < 0);
}

/* Keep the external spelling in the C locale. Never change the process
   locale, which is shared with the rest of Commander. */
static char nc_num_point(void) {
    const char *p = localeconv()->decimal_point;
    return p && p[0] && !p[1] ? p[0] : '.';
}
/* Unsigned accumulation works for all 64 bits, including the system
   C library on older Windows where strtoull is not always exported. */
static int nc_num_digits(const char *p, const char *end, unsigned base,
                         unsigned long long *value) {
    unsigned long long m = 0;
    if (p == end) return 0;
    while (p < end) {
        int c = *p++;
        unsigned d = c >= '0' && c <= '9' ? c-'0' :
                     c >= 'a' && c <= 'f' ? c-'a'+10 :
                     c >= 'A' && c <= 'F' ? c-'A'+10 : 16;
        if (d >= base || m > (ULLONG_MAX - d) / base) return 0;
        m = m * base + d;
    }
    *value = m;
    return 1;
}

static int nc_num_parse(const char *type, const char *s, NcEditNumber *out) {
    char buf[128], *end, *point;
    int typed = type && *type, neg, hex, as_float, real = 0;
    const char *p, *first;
    if (!s || !*s || !out || strlen(s) >= sizeof(buf)) return 0;
    memset(out, 0, sizeof(*out));
    if (*s == '\'') {
        if (typed && strcmp(type,"char")) return 0;
        if (!nc_num_char(s,out)) return 0;
        return typed || nc_num_integer(out, "int", out->magnitude, out->negative);
    }
    neg = *s == '-';
    p = s + (neg || *s == '+');
    hex = p[0] == '0' && (p[1] == 'x' || p[1] == 'X');
    if (hex) p += 2;
    first = p;
    const char *digits = hex ? "0123456789abcdefABCDEF" : "0123456789";
    p += strspn(p, digits);
    size_t count = (size_t)(p - first);
    if (*p == '.' || (!typed && *p == ',')) {
        real = 1;
        ++p;
        size_t more = strspn(p, digits);
        count += more;
        p += more;
    }
    if (!count) return 0;
    if (*p && strchr(hex ? "pP" : "eE", *p)) {
        const char *exp;
        real = 1;
        ++p;
        if (*p == '+' || *p == '-') ++p;
        exp = p;
        p += strspn(p,"0123456789");
        if (p == exp) return 0;
    } else if (hex && real) return 0;
    memcpy(buf, s, p - s);
    buf[p-s] = 0;
    as_float = !strcmp(p,"f") || !strcmp(p,"F");
    if (!real && !as_float && !(typed && (!strcmp(type,"double") ||
                          !strcmp(type,"float") || !strcmp(type,"ldouble")))) {
        char suffix[4];
        size_t i;
        if (strlen(p) > 3) return 0;
        for (i=0; p[i]; ++i) suffix[i] = p[i]=='u' ? 'U' : p[i]=='l' ? 'L' : p[i];
        suffix[i] = 0;
        if (i && strcmp(suffix,"U") && strcmp(suffix,"L") && strcmp(suffix,"LL") &&
            strcmp(suffix,"UL") && strcmp(suffix,"ULL") && strcmp(suffix,"LU") &&
            strcmp(suffix,"LLU")) return 0;
        if (neg && strchr(suffix,'U')) return 0;
        unsigned long long m;
        return nc_num_digits(first,p,hex ? 16u : 10u,&m) && nc_num_integer(out,type,m,neg);
    }
    if (*p && !as_float && strcmp(p,"L") && strcmp(p,"l")) return 0;
    point = strpbrk(buf, ".,");
    if (point) *point = nc_num_point();
    errno = 0;
#if defined(_WIN32) && defined(__TINYC__)
    /* Win64 TinyCC and its system CRT use double for long double. */
    out->real = strtod(buf,&end);
#else
    out->real = strtold(buf,&end);
#endif
    if (*end || !(out->real >= -LDBL_MAX && out->real <= LDBL_MAX) ||
        (errno && !out->real)) return 0;
    out->floating = 1;
    if (!typed || !strcmp(type,"double")) {
        if (typed && *p) return 0;
        out->kind = "double";
        out->value.d = strtod(buf,&end);
        if (!(out->value.d >= -DBL_MAX && out->value.d <= DBL_MAX) ||
            (!out->value.d && out->real)) return 0;
    } else if (!strcmp(type,"float")) {
        if (*p && !as_float) return 0;
        out->kind = "float";
#if defined(_WIN32) && defined(__TINYC__)
        /* The shortest spelling of FLT_MAX can be slightly above it.
           Keep the last half ulp, rejecting a value that rounds to infinity. */
        if (out->real >= 0x1.ffffffp127 || out->real <= -0x1.ffffffp127) return 0;
        out->value.f = out->real > FLT_MAX ? FLT_MAX :
                       out->real < -FLT_MAX ? -FLT_MAX : (float)out->real;
#else
        out->value.f = strtof(buf,&end);
#endif
        if (!(out->value.f >= -FLT_MAX && out->value.f <= FLT_MAX) ||
            (!out->value.f && out->real)) return 0;
    } else if (!strcmp(type,"ldouble")) {
        if (as_float) return 0;
        out->kind = "ldouble";
        out->value.ld = out->real;
    } else return 0;
    return !*end;
}

static int nc_num_step(const char *s) {
    NcEditNumber n;
    return nc_num_parse(NULL,s,&n) && n.real > 0;
}
static int nc_num_format_integer(char *out, size_t bytes, unsigned long long m, int neg) {
    int n = snprintf(out,bytes,"%s%llu", neg && m ? "-" : "", m);
    return n > 0 && (size_t)n < bytes;
}

static void nc_num_show(const char *type, const char *s, char *out, size_t bytes) {
    NcEditNumber n;
    if (!bytes) return;
    *out = 0;
    if (!nc_num_parse(type,s,&n)) return;
    if (!n.floating) {
        if (!nc_num_format_integer(out,bytes,n.magnitude,n.negative)) *out = 0;
    } else {
        size_t len = strlen(s);
        if (strchr("fFLl",s[len-1])) --len;
        if (len < bytes) {
            memcpy(out,s,len);
            out[len] = 0;
        }
    }
}

static int nc_num_shift(const char *type, const char *seen, const char *step, int direction,
                        char *out, size_t bytes) {
    NcEditNumber old, delta;
    if (!out || !bytes || (direction != 1 && direction != -1) ||
        !nc_num_parse(type,seen,&old) || !nc_num_parse(NULL,step,&delta) || delta.real <= 0) return 0;
    if (!old.floating && !delta.floating) {
        unsigned long long m = old.magnitude, d = delta.magnitude;
        int negative = old.negative;
        if (negative == (direction < 0)) {
            if (m > ULLONG_MAX - d) return 0;
            m += d;
        } else if (m >= d) m -= d;
        else { m = d-m; negative = !negative; }
        if (negative && m > (unsigned long long)LLONG_MAX + 1u) return 0;
        return nc_num_format_integer(out,bytes,m,negative);
    }
    long double sum = old.real + direction * delta.real;
    if (!(sum >= -DBL_MAX && sum <= DBL_MAX) || sum == old.real) return 0;
    double value = (double)sum;
    if ((!value && sum) || (long double)value == old.real) return 0;
    /* Shortest round-trip spelling for a fresh double. Keep a decimal point
       on integral results so the receiver still sees a floating input. */
    for (int digits=1; digits<=17; ++digits) {
        char text[64], *end, *sep;
        int n=snprintf(text,sizeof(text),"%.*g",digits,value);
        if (n <= 0 || (size_t)n >= sizeof(text)) return 0;
        if (strtod(text,&end) != value || *end) continue;
        sep = strchr(text,nc_num_point());
        if (sep) *sep = '.';
        if (!strpbrk(text,".eE")) { strcat(text,".0"); n+=2; }
        if ((size_t)n >= bytes) return 0;
        memcpy(out,text,(size_t)n+1);
        return 1;
    }
    return 0;
}
#endif
