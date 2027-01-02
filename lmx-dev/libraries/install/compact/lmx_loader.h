#ifndef LMX_LOADER_H
#define LMX_LOADER_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif
#if defined(_WIN32)
# if defined(LMX_LOADER_EXPORT)
#  define LI_API __declspec(dllexport)
# else
#  define LI_API __declspec(dllimport)
# endif
#else
# define LI_API __attribute__((visibility("default")))
#endif

/* Use one call at a time. Strings are NUL-terminated UTF-8, valid until
   return. Diagnostics use the host's stdout/stderr. Zero means success. */
LI_API int lmx_loader_check(void);
/* "about" writes the complete MIT license to stdout. Pass NULL for all
   strings after action, 0 for online and consent.
   "list" takes NULL for name and version. "add" and "remove" require both.
   Use "name@platform" to select the same foreign variant shown by "list".
   folder is optional. Only online && consent permits a network request.
   No installed code runs in this call. */
LI_API int lmx_loader_apply(const char *action, const char *name,
                            const char *version, const char *folder,
                            int online, int consent);
/* UTF-8 TSV, one LF-terminated row per signed variant, no header:
   name@platform, version, kind, bytes, needs, license, sha256, entry, local.
   local is 1 for this platform or "any", 0 otherwise. No payloads are read.
   Pass NULL, 0 to measure. *required includes the trailing NUL. A short
   buffer returns 1 and no partial rows. Read the refreshed cache offline
   on the second call. Errors return 2. */
LI_API int lmx_loader_list(const char *folder, int online, int consent,
                           void *buffer, size_t capacity, size_t *required);
/* selection: one or more "name@platform\tversion" pairs separated by LF.
   The platform and final LF are optional. Supply dependencies first.
   Requires consent. Only selected modules may be installed. On error,
   *completed counts the preceding verified installations (also on retry).
   No code from the modules is executed. */
LI_API int lmx_loader_install(const char *selection, const char *folder,
                              int online, int consent, size_t *completed);
#undef LI_API
#ifdef __cplusplus
}
#endif
#endif
