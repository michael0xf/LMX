/* In-process scalar module, ABI 1. The module owns the immutable description
 * and its strings until unload. call borrows argc longs and writes one long
 * on LMX_OK. All other return values are status codes from lmx.h. */
#ifndef LMX_MODULE_H
#define LMX_MODULE_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif

#define LMX_MODULE_ABI 1UL
typedef struct {
    const char *id, *name, *standard;
    size_t argc;
    int (*call)(const long *args, long *out);
} lmx_entry;

typedef struct {
    unsigned long abi;
    size_t count;
    const lmx_entry *entries;
} lmx_module;

#if defined(LMX_MODULE_BUILD) && defined(_WIN32)
__declspec(dllexport)
#elif defined(LMX_MODULE_BUILD) && defined(__GNUC__)
__attribute__((visibility("default")))
#endif
const lmx_module *lmx_module_v1(void);

#ifdef __cplusplus
}
#endif
#endif
