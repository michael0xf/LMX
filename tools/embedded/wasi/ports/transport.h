/* A non-blocking duplex stream in caller-owned WASM memory. A host may
 * refill the input, drain the output, then resume the same operation. */
#include <stdint.h>
#include <string.h>
#include <limits.h>

struct lmx_stream {
    const unsigned char *input;
    size_t length, consumed;
    unsigned char *output;
    size_t capacity, written;
    uint32_t eof;
};

static int stream_read(struct lmx_stream *io, void *data, size_t n, int again)
{
    if (!n) return 0;
    if (io->consumed >= io->length) return io->eof ? 0 : again;
    size_t remaining = io->length - io->consumed;
    if (n > remaining) n = remaining;
    if (n > INT_MAX) n = INT_MAX;
    memcpy(data, io->input + io->consumed, n);
    io->consumed += n;
    return (int)n;
}

static int stream_write(struct lmx_stream *io, const void *data, size_t n, int again)
{
    if (!n) return 0;
    if (io->written >= io->capacity) return again;
    size_t remaining = io->capacity - io->written;
    if (n > remaining) n = remaining;
    if (n > INT_MAX) n = INT_MAX;
    memcpy(io->output + io->written, data, n);
    io->written += n;
    return (int)n;
}
