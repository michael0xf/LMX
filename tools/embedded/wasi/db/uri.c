/* Database path extraction only. Leave DNS, host and option processing to a client. */
#include <mongoc/mongoc-error.h>
#include <mlib/intencode.h>
#include <mlib/str.h>
#include <stdio.h>

typedef struct { char *database; } mongoc_uri_t;
#define _mongoc_set_error bson_set_error
#define MONGOC_WARNING(...) fprintf(stderr, __VA_ARGS__)
#include "mongoc-uri.inc"

char *lmx_mongo_database(const char *input) {
    uri_parts parts;
    mongoc_uri_t uri = {0};
    bson_error_t error;
    if (!_decompose_uri_string(&parts, mstr_cstring(input), &error) || !parts.hosts.len ||
        !(mstr_cmp(parts.scheme, ==, mstr_cstring("mongodb")) ||
          mstr_cmp(parts.scheme, ==, mstr_cstring("mongodb+srv")))) return NULL;
    if (!_parse_path(&uri, parts.path, &error)) {
        bson_free(uri.database);
        return NULL;
    }
    return uri.database ? uri.database : bson_strdup("");
}
