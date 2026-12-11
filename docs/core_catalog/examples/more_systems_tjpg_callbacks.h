#ifndef MORE_SYSTEMS_TJPG_CALLBACKS_H
#define MORE_SYSTEMS_TJPG_CALLBACKS_H
#include <assert.h>
#include <string.h>
#include "tjpgd.h"
#include "more_systems_fixtures.h"
/* C callbacks only transport input and inspect decoder output. */
typedef struct { size_t offset; unsigned pixels; } more_systems_jpeg_io;
static size_t more_systems_jpeg_read(JDEC *decoder, uint8_t *out, size_t size) {
    more_systems_jpeg_io *io = decoder->device;
    size_t remaining = MORE_SYSTEMS_JPEG_SIZE - io->offset;
    if (size > remaining) size = remaining;
    if (out) memcpy(out, more_systems_jpeg + io->offset, size);
    io->offset += size;
    return size;
}
static int more_systems_jpeg_write(JDEC *decoder, void *bitmap, JRECT *rect) {
    more_systems_jpeg_io *io = decoder->device;
    const unsigned char *rgb = bitmap;
    unsigned count = (rect->right - rect->left + 1u) * (rect->bottom - rect->top + 1u);
    for (unsigned i = 0; i < count * 3; ++i) assert(rgb[i] == 128);
    io->pixels += count;
    return 1;
}
#endif
