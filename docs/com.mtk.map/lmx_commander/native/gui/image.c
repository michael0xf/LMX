/* Memory-only image port for graphical Commander. */
#define NC_IMAGE_BUILD
#include "image.h"
#include <limits.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <miniz.h>
#include <src/webp/decode.h>
#include <src/webp/demux.h>

#if UINT_MAX != 0xffffffffU || CHAR_BIT != 8
#error Commander requires 32-bit unsigned int and 8-bit bytes
#endif

/* Charge both decoders for live storage including the output raster.
   Each allocation has an aligned length prefix. On success ownership of
   the last block passes to the viewer, independently of the next job. */
#ifndef NC_IMAGE_WORK
#define NC_IMAGE_WORK (320u * 1024 * 1024)
#endif
typedef union { size_t total; long double alignment; } Block;
static size_t used;

static void *resize_block(void *ptr, size_t bytes) {
    Block *old = ptr ? (Block *)ptr - 1 : NULL;
    const size_t rest = used - (old ? old->total : 0);
    Block *block;
    if (!bytes || bytes > NC_IMAGE_WORK - sizeof(Block) ||
        rest > NC_IMAGE_WORK - sizeof(Block) - bytes) return NULL;
    block = (Block *)realloc(old, sizeof(Block) + bytes);
    if (!block) return NULL;
    block->total = sizeof(Block) + bytes;
    used = rest + block->total;
    return block + 1;
}

static void *new_block(size_t bytes) { return resize_block(NULL, bytes); }

static void *zero_block(size_t n, size_t size) {
    if (!size || n > NC_IMAGE_WORK / size) return NULL;
    void *data = new_block(n * size);
    if (data) memset(data, 0, n * size);
    return data;
}

static void release_block(void *ptr) {
    if (ptr) {
        Block *block = (Block *)ptr - 1;
        used -= block->total;
        free(block);
    }
}

/* Compile libwebp's allocation module once, here, with the same budget
   as stb. Its checked WebPSafeMalloc/Calloc/Free remain in effect. */
#define malloc new_block
#define calloc zero_block
#define free release_block
#include <src/utils/utils.c>
#undef free
#undef calloc
#undef malloc

#define STBI_MALLOC new_block
#define STBI_REALLOC resize_block
#define STBI_FREE release_block
#define STBI_ONLY_JPEG
#define STBI_ONLY_GIF
#define STBI_ONLY_BMP
#define STBI_ONLY_PNG
#define STBI_NO_STDIO
#define STBI_NO_LINEAR
#define STBI_NO_FAILURE_STRINGS
#define STBI_NO_SIMD
#define STBI_MAX_DIMENSIONS 65535
#define STB_IMAGE_IMPLEMENTATION
#include <stb_image.h>

static int within_limits(int w, int h) {
    return w > 0 && h > 0 && w <= STBI_MAX_DIMENSIONS && h <= STBI_MAX_DIMENSIONS &&
           h <= NC_IMAGE_RASTER / (4 * w);
}

static uint32_t le32(const unsigned char *p) {
    return p[0] | p[1] << 8 | p[2] << 16 | (uint32_t)p[3] << 24;
}

static uint32_t be32(const unsigned char *p) {
    return p[3] | p[2] << 8 | p[1] << 16 | (uint32_t)p[0] << 24;
}

/* stb skips PNG checksums and can accept a missing end of file. */
static int complete_png(const unsigned char *p, size_t size) {
    size_t pos = 8;
    while (size - pos >= 12) {
        size_t n = be32(p + pos);
        if (n > size - pos - 12 ||
            mz_crc32(0, p + pos + 4, n + 4) != be32(p + pos + 8 + n)) return 0;
        if (!memcmp(p + pos + 4, "IEND", 4)) return n == 0;
        pos += n + 12;
    }
    return 0;
}

/* Uncompressed BMP rows are padded to a four-byte boundary. */
static size_t bmp_stride(const unsigned char *p, size_t size, int w, int h) {
    if (size < 26 || le32(p + 2) > size) return 0;
    const size_t offset = le32(p + 10), dib = le32(p + 14);
    if (dib > size - 14 || offset < 14 + dib || offset > size) return 0;
    const unsigned char *bpp = p + (dib == 12 ? 24 : 28);
    const unsigned bits = bpp[0] | bpp[1] << 8;
    if (!bits || bits > 32) return 0;
    const size_t stride = ((size_t)w * bits + 31) / 32 * 4;
    return (size_t)h <= (size - offset) / stride ? stride : 0;
}

static unsigned char *first_webp(const unsigned char *data, size_t size,
                                 int *width, int *height) {
    if (le32(data + 4) != size - 8 ||
        !WebPGetInfo(data, size, width, height) || !within_limits(*width, *height))
        return NULL;
    const WebPData input = {data, size};
    WebPDemuxer *source = WebPDemux(&input);
    if (!source) return NULL;
    WebPIterator frame;
    unsigned char *rgba = NULL;
    if (WebPDemuxGetFrame(source, 1, &frame)) {
        if (frame.complete && frame.x_offset >= 0 && frame.y_offset >= 0 &&
            frame.width > 0 && frame.width <= *width - frame.x_offset &&
            frame.height > 0 && frame.height <= *height - frame.y_offset) {
            const size_t start = 4u * (frame.y_offset * *width + frame.x_offset);
            const size_t bytes = 4u * *width * *height;
            rgba = zero_block(1, bytes);
            if (rgba && !WebPDecodeRGBAInto(frame.fragment.bytes, frame.fragment.size,
                                            rgba + start, bytes - start, 4 * *width)) {
                release_block(rgba);
                rgba = NULL;
            }
        }
        WebPDemuxReleaseIterator(&frame);
    }
    WebPDemuxDelete(source);
    return rgba;
}

static unsigned char *first_image(const unsigned char *p, int bytes, int *w, int *h) {
    if (!memcmp(p, "RIFF", 4) && !memcmp(p + 8, "WEBP", 4))
        return first_webp(p, (size_t)bytes, w, h);
    stbi_info_res info = stbi_info2_from_memory(p, bytes);
    const int top_down = info.type == STBI_type_bmp && info.y < 0 && info.y != INT_MIN;
    unsigned char *normalized = NULL;
    if (top_down) info.y = -info.y;
    if (!within_limits(info.x, info.y)) return NULL;
    switch (info.type) {
    case STBI_type_png:
        if (!complete_png(p, bytes)) return NULL;
        break;
    case STBI_type_bmp: {
        const size_t stride = bmp_stride(p, bytes, info.x, info.y);
        if (!stride) return NULL;
        if (top_down) {
            /* The bundled stb tests the signed BMP height as an unsigned
               dimension. Convert only these files to ordinary bottom-up BMP. */
            const size_t off = le32(p + 10);
            normalized = new_block(bytes);
            if (!normalized) return NULL;
            memcpy(normalized, p, bytes);
            for (int i = 0; i < 4; ++i)
                normalized[22 + i] = (unsigned char)(info.y >> (8 * i));
            for (int y = 0; y < info.y; ++y)
                memcpy(normalized + off + y * stride, p + off + (info.y - 1 - y) * stride, stride);
            p = normalized;
        }
        break;
    }
    case STBI_type_gif:
        if (p[bytes - 1] != 0x3b) return NULL;
        break;
    case STBI_type_jpeg:
        if (p[bytes - 2] != 0xff || p[bytes - 1] != 0xd9) return NULL;
        break;
    default:
        return NULL;
    }
    unsigned char *rgba = stbi_load_from_memory(p, bytes, w, h, NULL, STBI_rgb_alpha);
    release_block(normalized);
    if (rgba && (*w != info.x || *h != info.y)) {
        release_block(rgba);
        return NULL;
    }
    return rgba;
}

int nc_image_decode(const unsigned char *input, int bytes,
                    unsigned int **pixels, int *width, int *height) {
    if (pixels) *pixels = NULL;
    if (width) *width = 0;
    if (height) *height = 0;
    if (!pixels || !width || !height || !input || bytes < 12 || bytes > NC_IMAGE_BYTES)
        return 0;
    int w = 0, h = 0;
    unsigned char *rgba = first_image(input, bytes, &w, &h);
    if (!rgba) return 0;
    unsigned int *out = (unsigned int *)rgba;
    for (int i = 0; i < w * h; ++i) {
        const unsigned char *p = rgba + 4 * i;
        out[i] = p[2] | p[1] << 8 | p[0] << 16 | (unsigned)p[3] << 24;
    }
    used -= ((Block *)rgba - 1)->total;
    *pixels = out;
    *width = w;
    *height = h;
    return 1;
}

void nc_image_free(unsigned int *pixels) {
    if (pixels) free((Block *)pixels - 1);
}
