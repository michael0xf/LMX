/* libxls requests a UTF-8 locale for Unicode cells. Convert directly from
   DJGPP wchar_t, without changing the process-wide DOS locale. */
#include <stdint.h>
#include <stdlib.h>
#include <errno.h>
#include <string.h>
#include "libxls/locale.h"

struct xls_dos_locale { unsigned max_codepoint; };
xls_locale_t xls_createlocale(void)
{
    xls_locale_t result = malloc(sizeof(*result));
    if (result) result->max_codepoint = 0x10ffff;
    return result;
}
void xls_freelocale(xls_locale_t locale) { free(locale); }

size_t xls_wcstombs_l(char *restrict out, const wchar_t *restrict in, size_t limit, xls_locale_t loc)
{
    size_t pos = 0;
    if (!loc || !in) {
        errno = EINVAL;
        return (size_t)-1;
    }
    while (*in) {
        uint32_t cp = *in++;
        if (cp >= 0xd800 && cp <= 0xdbff && *in >= 0xdc00 && *in <= 0xdfff)
            cp = 0x10000 + (cp - 0xd800) * 1024 + (*in++ - 0xdc00);
        if (cp > loc->max_codepoint || (cp >= 0xd800 && cp <= 0xdfff)) {
            errno = EILSEQ;
            return (size_t)-1;
        }
        unsigned n = cp <= 0x7f ? 1 : cp <= 0x7ff ? 2 : cp <= 0xffff ? 3 : 4;
        if (out) {
            if (n > limit - pos) return pos;
            for (unsigned i = n - 1; i; --i) {
                out[pos+i] = (char)(0x80 | (cp & 63));
                cp >>= 6;
            }
            out[pos] = (char)((n == 1 ? 0 : n == 2 ? 0xc0 : n == 3 ? 0xe0 : 0xf0) | cp);
        }
        pos += n;
    }
    if (out && pos < limit) out[pos] = 0;
    return pos;
}
