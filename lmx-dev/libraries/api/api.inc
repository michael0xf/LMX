/* C ABI 1. Included by the compact host, after the generated kernel.
   Kernel records and names never cross the shared library boundary. */
#include "lmx_module.h"
#include <limits.h>
#include <math.h>
#include <float.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define API_BYTES ((size_t)256 * 1024 * 1024)
#define API_DEPTH 256
typedef struct {
    int code;
    char message[256], operation[96];
    size_t line, column, offset;
    const char *path;
} api_error;

struct lmx_ctx {
    size_t live;
    api_error err;
    LmThreadState thread;
    struct li_session port;
};

typedef struct {
    int kind, range, atom;
    KernelLmx *group, *key;
    const size_t *indices;
    const void *bytes;
    size_t length;
    long integer;
    double real;
} api_item;

/* Byte strings and untyped absence have no ordinary LMX spelling.
   Remember their kind on the corresponding private kernel record. */
typedef struct api_special {
    struct api_special *next;
    KernelLmx *record;
    int kind;
} api_special;

typedef struct {
    KernelArena *arena;
    KernelLmx *root;
    size_t refs, version;
    api_special *special;
    void *owned;
    void *library;
    const lmx_module *module;
} api_doc;

typedef struct api_table api_table;
static void api_table_free(api_table *t);

struct lmx_val {
    lmx_ctx *ctx;
    api_doc *doc;
    size_t version;
    api_item item;
    api_table *table;
    const lmx_entry *method;
    /* Iterating a large graph with at/key stays linear, even with hidden marks. */
    size_t scan_version, scan_index, scan_slot;
};

static int api_fail(lmx_ctx *c, int code, const char *message)
{
    if (c) {
        c->err.code = code;
        snprintf(c->err.message, sizeof c->err.message, "%s", message);
    }
    return code;
}

static int api_error_code(lmx_ctx *c, int code)
{
    const char *s;
    switch (code) {
    case LMX_ARGUMENT: s = "Invalid argument"; break;
    case LMX_CONTEXT: s = "Value belongs to a different context"; break;
    case LMX_STALE: s = "The document has changed"; break;
    case LMX_TYPE: s = "Unexpected value type"; break;
    case LMX_AMBIGUOUS: s = "More than one field has that name"; break;
    case LMX_NOT_FOUND: s = "Field not found"; break;
    case LMX_RANGE: s = "Index or number is out of range"; break;
    case LMX_MEMORY: s = "Cannot allocate memory"; break;
    case LMX_BUSY: s = "Kernel is busy"; break;
    case LMX_LIMIT: s = "Size or depth limit exceeded"; break;
    case LMX_DENIED: s = "This value cannot be changed"; break;
    case LMX_FORMAT: s = "Value has no ordinary LMX representation"; break;
    case LMX_UNAVAILABLE: s = "Operation is unavailable in this context"; break;
    default: s = "Operation failed"; break;
    }
    return api_fail(c, code, s);
}

static void api_reset(lmx_ctx *c, const char *op)
{
    memset(&c->err, 0, sizeof c->err);
    snprintf(c->err.operation, sizeof c->err.operation, "%s", op);
}

/* A context is used sequentially. Independent callers never wait for
   one another. Reject recursive use on a live kernel stack only. */
static void api_leave(lmx_ctx *c)
{
    (void)c;
    ak_set(NULL);
}

static int api_enter(lmx_ctx *c, const char *op)
{
    if (!c) return LMX_ARGUMENT;
    api_reset(c, op);
    if (!li_tls_ready) return api_error_code(c, LMX_MEMORY);
    if (ak_get()) return api_error_code(c, LMX_BUSY);
    if (ak_set(&c->thread)) return api_error_code(c, LMX_MEMORY);
    return 0;
}

static int api_turn(lmx_ctx *c, const void *source, size_t length, int closing)
{
    struct li_session *port = &c->port;
    char *args[] = {"lmx-embedded", NULL};
    int rc;
    if (ak_set(port->state)) return -1;
    port->source = source;
    port->length = length;
    port->closing = closing;
    li_port = port;
    rc = port->settling ? ak_finish(port->root, 0) : li_generated_main(1, args);
    li_port = NULL;
    port->source = NULL;
    port->length = 0;
    if (!port->root && ak_get()) ak_free_tls();
    port->state = ak_get();
    if (ak_set(&c->thread)) return -1;
    return rc;
}

static int api_check(lmx_ctx *c, const lmx_val *v)
{
    if (!v) return api_error_code(c, LMX_ARGUMENT);
    if (c != v->ctx) return api_error_code(c, LMX_CONTEXT);
    if (v->version != v->doc->version &&
        (!v->item.group || v->item.group != v->doc->root || v->table))
        return api_error_code(c, LMX_STALE);
    return 0;
}

static int api_begin(lmx_val *v, const char *op)
{
    if (!v) return LMX_ARGUMENT;
    if (api_enter(v->ctx, op)) return v->ctx->err.code;
    if (api_check(v->ctx, v)) {
        api_leave(v->ctx);
        return v->ctx->err.code;
    }
    return 0;
}

static void api_unload(api_doc *d);
static void api_drop(api_doc *d)
{
    if (!d || --d->refs) return;
    while (d->special) {
        api_special *s = d->special;
        d->special = s->next;
        free(s);
    }
    if (d->library) api_unload(d);
    if (d->arena) ak_destroy(d->arena);
    free(d->owned);
    free(d);
}

static api_doc *api_document(lmx_ctx *c, int graph)
{
    api_doc *d = calloc(1, sizeof *d);
    if (d) {
        d->refs = 1;
        if (!graph || ((d->arena = ak_create(4096)) && !ak_start(d->arena))) return d;
        api_drop(d);
    }
    api_error_code(c, LMX_MEMORY);
    return NULL;
}

static lmx_val *api_handle(lmx_ctx *c, api_doc *d, api_item x)
{
    lmx_val *v = calloc(1, sizeof *v);
    if (!v) { api_error_code(c, LMX_MEMORY); return NULL; }
    ++c->live;
    ++d->refs;
    v->ctx = c;
    v->doc = d;
    v->version = d->version;
    v->item = x;
    return v;
}

static int api_utf8(const void *p, size_t n)
{
    size_t i = 0;
    while (i < n) if (ak_utf8((char *)p, n, &i) < 0) return 0;
    return 1;
}

static lmx_val *api_value(lmx_ctx *c, api_item x)
{
    api_doc *d;
    lmx_val *v = NULL;
    if (x.length > API_BYTES) { api_error_code(c, LMX_LIMIT); return NULL; }
    if (x.length && !x.bytes) { api_error_code(c, LMX_ARGUMENT); return NULL; }
    if (x.kind == LMX_TEXT && !api_utf8(x.bytes, x.length)) {
        api_fail(c, LMX_ARGUMENT, "Invalid UTF-8"); return NULL;
    }
    d = api_document(c, 0);
    if (!d) return NULL;
    if (x.length) {
        d->owned = malloc(x.length);
        if (!d->owned) { api_error_code(c, LMX_MEMORY); api_drop(d); return NULL; }
        x.bytes = memcpy(d->owned, x.bytes, x.length);
    } else x.bytes = NULL;
    v = api_handle(c, d, x);
    api_drop(d);
    return v;
}

static lmx_val *api_empty(lmx_ctx *c, int kind)
{
    api_doc *d;
    lmx_val *v = NULL;
    if (kind == LMX_NULL) return api_value(c, (api_item){.kind = kind});
    if (kind != LMX_STRUCT && kind != LMX_ARRAY) {
        api_error_code(c, LMX_TYPE); return NULL;
    }
    d = api_document(c, 1);
    if (d) {
        d->root = ak_group(d->arena, NULL, 0);
        if (d->root) v = api_handle(c, d, (api_item){.kind = kind, .group = d->root});
        else api_error_code(c, LMX_MEMORY);
        api_drop(d);
    }
    return v;
}

unsigned long LMX_CALL lmx_abi(void) { return LMX_ABI_1; }
lmx_ctx *LMX_CALL lmx_open(unsigned long abi)
{
    return abi == LMX_ABI_1 ? calloc(1, sizeof(lmx_ctx)) : NULL;
}
int LMX_CALL lmx_close(lmx_ctx *c)
{
    if (!c) return LMX_ARGUMENT;
    if (api_enter(c, "lmx_close")) return c->err.code;
    if (c->live) api_fail(c, LMX_BUSY, "Release outstanding values first");
    else if (c->port.root && api_turn(c, NULL, 0, 1) != 0)
        api_fail(c, LMX_BUSY, "Cannot close message session");
    api_leave(c);
    if (c->err.code) return c->err.code;
    free(c);
    return LMX_OK;
}
int LMX_CALL lmx_status(lmx_ctx *c) { return c ? c->err.code : LMX_ARGUMENT; }
const char *LMX_CALL lmx_error(lmx_ctx *c) { return c ? c->err.message : "Invalid context"; }
void LMX_CALL lmx_release(lmx_val *v)
{
    if (!v) return;
    --v->ctx->live;
    api_table_free(v->table);
    api_drop(v->doc);
    free(v);
}

static lmx_val *api_make(lmx_ctx *c, const char *op, api_item x)
{
    lmx_val *v = NULL;
    if (api_enter(c, op)) return NULL;
    if (x.kind == LMX_BOOL && x.integer != 0 && x.integer != 1) api_error_code(c, LMX_ARGUMENT);
    else if (x.kind == LMX_REAL && !isfinite(x.real)) api_error_code(c, LMX_RANGE);
    else v = api_value(c, x);
    api_leave(c);
    return v;
}
lmx_val *LMX_CALL lmx_new(lmx_ctx *c, int kind)
{
    lmx_val *v;
    if (api_enter(c, "lmx_new")) return NULL;
    v = api_empty(c, kind);
    api_leave(c);
    return v;
}
lmx_val *LMX_CALL lmx_long(lmx_ctx *c, long x)
{ return api_make(c, "lmx_long", (api_item){.kind = LMX_INTEGER, .integer = x}); }
lmx_val *LMX_CALL lmx_bool(lmx_ctx *c, int x)
{ return api_make(c, "lmx_bool", (api_item){.kind = LMX_BOOL, .integer = x}); }
lmx_val *LMX_CALL lmx_double(lmx_ctx *c, double x)
{ return api_make(c, "lmx_double", (api_item){.kind = LMX_REAL, .real = x}); }
lmx_val *LMX_CALL lmx_text(lmx_ctx *c, const char *s, size_t n)
{ return api_make(c, "lmx_text", (api_item){.kind = LMX_TEXT, .bytes = s, .length = n}); }
lmx_val *LMX_CALL lmx_bytes(lmx_ctx *c, const void *p, size_t n)
{ return api_make(c, "lmx_bytes", (api_item){.kind = LMX_BYTES, .bytes = p, .length = n}); }

static KernelLmx *api_parse(lmx_ctx *c, api_doc *d, const char *s, size_t n)
{
    P0Document *refused = NULL;
    KernelLmx *g = ak_read(d->arena, (char *)(s ? s : ""), n, &refused);
    if (!g) {
        if (refused) {
            size_t line = 1, i = 0;
            api_fail(c, LMX_PARSE, refused->message ? refused->message : "Invalid document");
            c->err.line = refused->line ? refused->line : 1;
            c->err.column = refused->column ? refused->column : 1;
            while (i < n && line < c->err.line) if (s[i++] == '\n') ++line;
            c->err.offset = c->err.column - 1 < n - i ? i + c->err.column - 1 : n;
        } else api_error_code(c, LMX_MEMORY);
    }
    if (refused) ak_refusal(refused);
    return g;
}

lmx_val *LMX_CALL lmx_read(lmx_ctx *c, const void *p, size_t n)
{
    api_doc *d;
    lmx_val *v = NULL;
    if (api_enter(c, "lmx_read")) return NULL;
    if (n > API_BYTES) api_error_code(c, LMX_LIMIT);
    else if (!p && n) api_error_code(c, LMX_ARGUMENT);
    else if (!api_utf8(p, n)) api_fail(c, LMX_PARSE, "Invalid UTF-8");
    else if ((d = api_document(c, 1)) != NULL) {
        d->root = api_parse(c, d, p, n);
        if (d->root) v = api_handle(c, d, (api_item){.kind = LMX_STRUCT, .group = d->root});
        api_drop(d);
    }
    api_leave(c);
    return v;
}

/* All results, including a refusal, are ordinary independent LMX
   documents. The request arena and transport buffer never escape. */
lmx_val *LMX_CALL lmx_message(lmx_ctx *c, const void *p, size_t n)
{
    lmx_val *v = NULL;
    if (api_enter(c, "lmx_message")) return NULL;
    if (c->port.settling) api_error_code(c, LMX_BUSY);
    else if (n > API_BYTES) api_error_code(c, LMX_LIMIT);
    else if (!p && n) api_error_code(c, LMX_ARGUMENT);
    else if (!n || memchr(p, 0, n) || !api_utf8(p, n))
        api_fail(c, LMX_PARSE, "Expected one UTF-8 message");
#if defined(LMX_COMPACT_SDK)
    /* No host application is registered in the standalone language library.
       Never send a message to the installer's command-line entry point. */
    else api_fail(c, LMX_UNAVAILABLE, "No application message handler in Compact");
#else
    else {
        api_doc *d;
        int rc = api_turn(c, p, n, 0);
        char *reply = c->port.reply;
        c->port.reply = NULL;
        if (rc == 0) api_fail(c, LMX_PARSE, "Invalid message or invocation");
        else if (rc != 1 || !reply) api_fail(c, LMX_UNKNOWN_OUTCOME, "No reply from the LMX application");
        else if ((d = api_document(c, 1)) != NULL) {
            d->root = api_parse(c, d, reply, strlen(reply));
            if (d->root) v = api_handle(c, d, (api_item){.kind = LMX_STRUCT, .group = d->root});
            api_drop(d);
        }
        free(reply);
    }
#endif
    api_leave(c);
    return v;
}

#include "values.inc"
#include "edit.inc"
#include "operations.inc"
