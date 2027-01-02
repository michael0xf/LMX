/* The WASM llhttp_alloc API supplies its own callback table. Keep its
 * streaming events on the parser that generated them, without global state.
 * llhttp_init with custom settings remains available for raw data callbacks. */
#include <llhttp.h>
#include <string.h>
#include <stddef.h>

enum fields {
    STARTS, URL_BYTES, STATUS_BYTES, FIELD_BYTES, VALUE_BYTES,
    HEADERS, STATUS, UPGRADE, KEEP_ALIVE, BODY_BYTES, FINISHES, FIELD_COUNT
};

size_t lmx_http_stats_size(void) { return FIELD_COUNT * sizeof(uint32_t); }

void lmx_http_stats(llhttp_t *parser, uint32_t *stats) {
    if (stats) memset(stats, 0, lmx_http_stats_size());
    parser->data = stats;
}

static int count(llhttp_t *parser, enum fields field, size_t length) {
    uint32_t *stats = parser->data;
    if (stats) stats[field] += length;
    return 0;
}

int wasm_on_message_begin(llhttp_t *p) { return count(p, STARTS, 1); }
int wasm_on_message_complete(llhttp_t *p) { return count(p, FINISHES, 1); }
int wasm_on_url(llhttp_t *p, const char *s, size_t n) { return count(p, URL_BYTES, n); }
int wasm_on_status(llhttp_t *p, const char *s, size_t n) { return count(p, STATUS_BYTES, n); }
int wasm_on_header_field(llhttp_t *p, const char *s, size_t n) { return count(p, FIELD_BYTES, n); }
int wasm_on_header_value(llhttp_t *p, const char *s, size_t n) { return count(p, VALUE_BYTES, n); }
int wasm_on_body(llhttp_t *p, const char *s, size_t n) { return count(p, BODY_BYTES, n); }
int wasm_on_headers_complete(llhttp_t *p, int status, uint8_t upgrade, int keep_alive) {
    uint32_t *stats = p->data;
    if (stats) {
        stats[HEADERS]++;
        stats[STATUS] = status;
        stats[UPGRADE] = upgrade;
        stats[KEEP_ALIVE] = keep_alive;
    }
    return 0;
}
