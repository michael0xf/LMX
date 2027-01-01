#ifndef LMX_LOADER_H
#define LMX_LOADER_H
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
#undef LI_API
#ifdef __cplusplus
}
#endif
#endif
