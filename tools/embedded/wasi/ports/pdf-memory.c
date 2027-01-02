#include <pdfio.h>
#include <string.h>

/* Caller supplies three wasm32 words: destination, capacity, bytes written.
 * The callback never writes past the end of the supplied buffer. */
struct output {
    unsigned char *bytes;
    size_t capacity;
    size_t used;
};

static ssize_t append_pdf(void *ctx, const void *data, size_t length) {
    struct output *out = ctx;
    if (length > out->capacity - out->used) return -1;
    memcpy(out->bytes + out->used, data, length);
    out->used += length;
    return (ssize_t)length;
}

pdfio_file_t *lmx_pdf_open(struct output *out) {
    if (!out || !out->bytes || !out->capacity) return NULL;
    out->used = 0;
    return pdfioFileCreateOutput(append_pdf, out, NULL, NULL, NULL, NULL, NULL);
}
