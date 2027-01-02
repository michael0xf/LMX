/* L2 uses UTF-8 request strings and results. The pointer returned by
 * lmx_result stays valid until the next call in this guest. */
#ifndef LMX_WASI_SERVICES_H
#define LMX_WASI_SERVICES_H
#include <string.h>
#include <stdint.h>
#include <stdio.h>
__attribute__((import_module("lmx"), import_name("call")))
extern int lmx_dispatch(const char *, size_t, const char *, size_t, char *, size_t);
static char lmx_reply[1048576];
static int lmx_call(const char *service, const char *value) {
    return lmx_dispatch(service, strlen(service), value, strlen(value), lmx_reply, sizeof(lmx_reply));
}
static const char *lmx_result(void) { return lmx_reply; }
static int lmx_has(const char *service) {
    return lmx_call("has",service) >= 0 && strcmp(lmx_reply,"true")==0;
}
#endif
