/* LMX embedding interface, ABI 1.
 * C90 callers, native C calling convention. No dependency on Python headers.
 * Every non-null lmx_val result owns one reference, including lookups.
 * Release it exactly once. No value is represented by a null pointer.
 */
#ifndef LMX_EMBED_H
#define LMX_EMBED_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif

#ifndef LMX_API
#define LMX_API
#endif
#ifndef LMX_CALL
#if defined(_WIN32)
#define LMX_CALL __cdecl
#else
#define LMX_CALL
#endif
#endif

#define LMX_ABI_1 1UL
typedef struct lmx_ctx lmx_ctx;
typedef struct lmx_val lmx_val;

enum lmx_status_code {
    LMX_OK = 0, LMX_NOT_FOUND = 1, LMX_TYPE = 2, LMX_RANGE = 3,
    LMX_PARSE = 4, LMX_AMBIGUOUS = 5, LMX_STALE = 6, LMX_BUSY = 7,
    LMX_LIMIT = 8, LMX_MEMORY = 9, LMX_CONTEXT = 10, LMX_DENIED = 11,
    LMX_UNAVAILABLE = 12, LMX_FORMAT = 13, LMX_IO = 14,
    LMX_FOREIGN = 15, LMX_CANCELLED = 16, LMX_UNKNOWN_OUTCOME = 17,
    LMX_ARGUMENT = 18, LMX_CONFLICT = 19
};
enum lmx_kind_code {
    LMX_NULL = 1, LMX_BOOL, LMX_INTEGER, LMX_REAL, LMX_TEXT, LMX_BYTES,
    LMX_STRUCT, LMX_ARRAY, LMX_LINK, LMX_METHOD, LMX_RESOURCE, LMX_OTHER
};

/* Status and kind codes cross the boundary as int. No enums by value. */
LMX_API unsigned long LMX_CALL lmx_abi(void);
LMX_API lmx_ctx *LMX_CALL lmx_open(unsigned long abi);
LMX_API int LMX_CALL lmx_close(lmx_ctx *c);
LMX_API int LMX_CALL lmx_status(lmx_ctx *c);
LMX_API const char *LMX_CALL lmx_error(lmx_ctx *c);
LMX_API lmx_val *LMX_CALL lmx_diagnostic(lmx_ctx *c);
LMX_API void LMX_CALL lmx_release(lmx_val *v);

/* One actor turn on the calling thread. Use a context sequentially.
 * The reply is an owned document. Release it with lmx_release. */
LMX_API lmx_val *LMX_CALL lmx_message(lmx_ctx *c, const void *p, size_t n);

/* Read LMX data without running it. Write returns owned UTF-8 bytes. */
LMX_API lmx_val *LMX_CALL lmx_read(lmx_ctx *c, const void *p, size_t n);
LMX_API lmx_val *LMX_CALL lmx_write(lmx_val *v);
LMX_API int LMX_CALL lmx_kind(lmx_val *v, int *kind);
LMX_API int LMX_CALL lmx_count(lmx_val *v, size_t *n);
LMX_API lmx_val *LMX_CALL lmx_at(lmx_val *v, size_t index);
LMX_API lmx_val *LMX_CALL lmx_key(lmx_val *v, size_t index);
LMX_API lmx_val *LMX_CALL lmx_get(lmx_val *v, const char *key);
LMX_API lmx_val *LMX_CALL lmx_nth(lmx_val *v, const char *key,
                                  size_t bytes, size_t occurrence);
LMX_API int LMX_CALL lmx_as_long(lmx_val *v, long *out);
LMX_API int LMX_CALL lmx_as_double(lmx_val *v, double *out);
LMX_API int LMX_CALL lmx_view(lmx_val *v, const void **p, size_t *bytes);

/* Constructors copy caller data. Changes copy values into one document. */
LMX_API lmx_val *LMX_CALL lmx_new(lmx_ctx *c, int kind);
LMX_API lmx_val *LMX_CALL lmx_long(lmx_ctx *c, long x);
LMX_API lmx_val *LMX_CALL lmx_double(lmx_ctx *c, double x);
LMX_API lmx_val *LMX_CALL lmx_bool(lmx_ctx *c, int x);
LMX_API lmx_val *LMX_CALL lmx_text(lmx_ctx *c, const char *s, size_t n);
LMX_API lmx_val *LMX_CALL lmx_bytes(lmx_ctx *c, const void *p, size_t n);
LMX_API int LMX_CALL lmx_put_long(lmx_val *v, const char *key, long x);
LMX_API int LMX_CALL lmx_put(lmx_val *v, const char *key, lmx_val *value);
LMX_API int LMX_CALL lmx_append(lmx_val *v, const char *key, lmx_val *value);
LMX_API int LMX_CALL lmx_erase(lmx_val *v, size_t index);

/* Built-in operations and explicitly attached adapters share one dispatcher.
 * Null input/options mean omitted, never an explicit null value. */
LMX_API lmx_val *LMX_CALL lmx_do(lmx_ctx *c, const char *operation,
                                 lmx_val *input, lmx_val *options);
LMX_API lmx_val *LMX_CALL lmx_bind(lmx_val *owner, const char *name);
LMX_API lmx_val *LMX_CALL lmx_invoke(lmx_val *method, size_t argc,
                                     lmx_val *const *argv, lmx_val *named);

#ifdef __cplusplus
}
#endif
#endif
