/* Build real BSON commands. The caller owns and frees the resulting document. */
#include <mongoc/mongoc-read-concern.h>
#include <mongoc/mongoc-write-concern.h>

bson_t *lmx_find(const char *collection, const bson_t *filter, const char *level) {
    bson_t *doc = bson_new();
    mongoc_read_concern_t *rc = mongoc_read_concern_new();
    bool ok = BSON_APPEND_UTF8(doc, "find", collection)
           && BSON_APPEND_DOCUMENT(doc, "filter", filter)
           && mongoc_read_concern_set_level(rc, level)
           && mongoc_read_concern_append(rc, doc);
    mongoc_read_concern_destroy(rc);
    if (ok) return doc;
    bson_destroy(doc);
    return NULL;
}

bson_t *lmx_insert(const char *collection, const bson_t *data, int32_t w, int journal, int32_t timeout) {
    bson_t *doc = bson_new();
    bson_t array = BSON_INITIALIZER;
    mongoc_write_concern_t *wc = mongoc_write_concern_new();
    mongoc_write_concern_set_w(wc, w);
    if (journal >= 0) mongoc_write_concern_set_journal(wc, journal != 0);
    mongoc_write_concern_set_wtimeout(wc, timeout);
    bool ok = mongoc_write_concern_is_valid(wc)
           && BSON_APPEND_UTF8(doc, "insert", collection)
           && BSON_APPEND_DOCUMENT(&array, "0", data)
           && BSON_APPEND_ARRAY(doc, "documents", &array)
           && mongoc_write_concern_append(wc, doc);
    mongoc_write_concern_destroy(wc);
    bson_destroy(&array);
    if (ok) return doc;
    bson_destroy(doc);
    return NULL;
}
