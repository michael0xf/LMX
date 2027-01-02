// Internal ABI for the calls made by Commander. BSON is already linked
// for the native client. Binary SQL values never pass through a JS string.
#pragma once
#include "client_internal.h"
#include <stdio.h>

__attribute__((import_module("lmx_db"), import_name("request")))
extern int lmx_db_request(const uint8_t *, int);
__attribute__((import_module("lmx_db"), import_name("receive")))
extern int lmx_db_receive(uint8_t *, int);

static inline int number(const bson_t *doc, const char *key) {
    bson_iter_t it;
    return doc && bson_iter_init_find(&it, doc, key) ? (int)bson_iter_as_int64(&it) : 0;
}

static inline char *text(const bson_t *doc, const char *key) {
    bson_iter_t it;
    return doc && bson_iter_init_find(&it, doc, key) && BSON_ITER_HOLDS_UTF8(&it)
        ? (char *)bson_iter_utf8(&it, NULL) : "";
}

static inline bson_t *call(const char *op, int id, bson_t *args, int *error) {
    bson_t empty = BSON_INITIALIZER;
    if (!args) args = &empty;
    int size = BSON_APPEND_UTF8(args, "op", op) && BSON_APPEND_INT32(args, "id", id)
        ? lmx_db_request(bson_get_data(args), args->len) : -1;
    bson_destroy(args);
    uint8_t *data = size >= 5 && size <= 32*1024*1024 ? malloc(size) : NULL;
    bson_t *doc = data && lmx_db_receive(data, size) == size ? bson_new_from_data(data, size) : NULL;
    free(data);
    if (error) *error = number(doc, "error");
    if (!number(doc, "ok")) { bson_destroy(doc); return NULL; }
    return doc;
}

static inline bool perform(const char *op, int id, bson_t *args) {
    bson_t *reply = call(op, id, args, NULL);
    if (!reply) return false;
    bson_destroy(reply);
    return true;
}

static inline void keynum(char *buf, int n) {
    snprintf(buf, 16, "%d", n);
}
