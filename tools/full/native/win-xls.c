/* libxls only uses this locale for UTF-8 strings. MinGW's MSVCRT can
   reject ".65001". Keep a real CRT handle, but convert explicitly. */
#include <windows.h>
#include <errno.h>
#include <stdlib.h>
#include <string.h>
#include <libxls/locale.h>

xls_locale_t xls_createlocale(void)
{
    return _create_locale(LC_CTYPE, "C");
}

void xls_freelocale(xls_locale_t locale)
{
    if (locale) _free_locale(locale);
}

size_t xls_wcstombs_l(char *restrict out, const wchar_t *restrict text,
                      size_t limit, xls_locale_t locale)
{
    if (!text || !locale) {
        errno = EINVAL;
        return (size_t)-1;
    }
    /* The sizing call includes NUL. libxls passes exactly the payload
       length on its second call and supplies its own trailing zero. */
    int needed = WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, text, -1,
                                     NULL, 0, NULL, NULL);
    if (!needed) {
        errno = EILSEQ;
        return (size_t)-1;
    }
    size_t bytes = (size_t)needed - 1;
    if (!out || !limit) return out ? 0 : bytes;
    char *dest = limit >= (size_t)needed ? out : malloc(needed);
    if (!dest) return (size_t)-1;
    if (WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, text, -1,
                            dest, needed, NULL, NULL) != needed) {
        if (dest != out) free(dest);
        errno = EILSEQ;
        return (size_t)-1;
    }
    if (dest != out) {
        while (limit && (dest[limit] & 0xc0) == 0x80) --limit;
        memcpy(out, dest, limit);
        free(dest);
        bytes = limit;
    }
    return bytes;
}
