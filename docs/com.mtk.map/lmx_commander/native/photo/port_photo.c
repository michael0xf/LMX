#include "port_photo.h"
#include "../gui/image.h"
#include <stdlib.h>
#include <string.h>

#define STB_IMAGE_RESIZE_STATIC
#define STB_IMAGE_RESIZE_IMPLEMENTATION
#include <stb_image_resize2.h>

#ifdef NC_IMAGE_TERMINAL
/* Terminal nc_image has a JPEG decoder but no JPEG encoder. Use the same
   memory-only writer and quality as the window codec. */
#define STBI_WRITE_NO_STDIO
#define STB_IMAGE_WRITE_STATIC
#define STB_IMAGE_WRITE_IMPLEMENTATION
#include <stb_image_write.h>

typedef struct {
    unsigned char *data;
    int size, capacity;
} PhotoJpeg;

static void photo_append(void *context, void *chunk, int count) {
    PhotoJpeg *out = context;
    if (out->size < 0 || !count) return;
    if (count < 0 || count > NC_IMAGE_BYTES - out->size) {
        out->size = -1;
        return;
    }
    if (out->size + count > out->capacity) {
        int capacity = out->capacity ? out->capacity : 4096;
        while (capacity < out->size + count) capacity *= 2;
        unsigned char *next = realloc(out->data, (size_t)capacity);
        if (!next) {
            out->size = -1;
            return;
        }
        out->data = next;
        out->capacity = capacity;
    }
    memcpy(out->data + out->size, chunk, (size_t)count);
    out->size += count;
}

static int photo_jpeg(unsigned *pixels, int w, int h, unsigned char **data) {
    /* Pack RGB into the private raster. Three bytes written per four
       consumed, so the next source pixel is always untouched. */
    unsigned char *rgb = (unsigned char *)pixels;
    for (int i = 0; i < w * h; ++i) {
        unsigned p = pixels[i], alpha = p >> 24;
        for (int c = 0; c < 3; ++c) {
            unsigned v = (p >> (16 - 8 * c)) & 255u;
            rgb[3 * i + c] = (unsigned char)((v * alpha + 255 * (255 - alpha) + 127) / 255);
        }
    }
    PhotoJpeg out = {0};
    if (!stbi_write_jpg_to_func(photo_append, &out, w, h, 3, rgb, 95) || out.size <= 0) {
        free(out.data);
        return 0;
    }
    *data = out.data;
    return out.size;
}
#endif

/* Only IFD0 describes the main image. Do not follow pointers to camera
   data or thumbnails. Treat absent or malformed orientation as upright. */
static unsigned photo_u16(const unsigned char *p, int le) {
    return le ? (unsigned)p[1] * 256 + p[0] : (unsigned)p[0] * 256 + p[1];
}

static unsigned photo_u32(const unsigned char *p, int le) {
    return (photo_u16(p + (le ? 2 : 0), le) << 16) | photo_u16(p + (le ? 0 : 2), le);
}

static int photo_exif(const unsigned char *p, size_t n) {
    if (n < 8) return 1;
    int le = !memcmp(p, "II*\0", 4);
    if (!le && memcmp(p, "MM\0*", 4)) return 1;
    size_t off = photo_u32(p + 4, le);
    if (off < 8 || off > n - 2) return 1;
    unsigned count = photo_u16(p + off, le);
    if (count > (n - off - 2) / 12) return 1;
    for (unsigned i = 0; i < count; ++i) {
        const unsigned char *entry = p + off + 2 + i * 12;
        if (photo_u16(entry, le) == 274 && photo_u16(entry + 2, le) == 3 &&
            photo_u32(entry + 4, le) == 1) {
            unsigned o = photo_u16(entry + 8, le);
            if (o >= 1 && o <= 8) return (int)o;
        }
    }
    return 1;
}

static int photo_orientation(const unsigned char *p, size_t n) {
    if (n >= 8 && !memcmp(p, "\211PNG\r\n\032\n", 8)) {
        for (size_t i = 8; i + 12 <= n;) {
            size_t len = photo_u32(p + i, 0);
            if (len > n - i - 12 || !memcmp(p + i + 4, "IEND", 4)) break;
            if (!memcmp(p + i + 4, "eXIf", 4)) return photo_exif(p + i + 8, len);
            i += len + 12;
        }
    } else if (n >= 2 && p[0] == 255 && p[1] == 216) {
        size_t i = 2;
        while (i < n && p[i] == 255) {
            while (i < n && p[i] == 255) ++i;
            if (i + 3 > n || p[i] == 0xda || p[i] == 0xd9) break;
            unsigned marker = p[i++];
            if (marker == 1 || (marker >= 0xd0 && marker <= 0xd7)) continue;
            size_t len = photo_u16(p + i, 0);
            if (len < 2 || len > n - i) break;
            if (marker == 0xe1 && len >= 8 && !memcmp(p + i + 2, "Exif\0\0", 6))
                return photo_exif(p + i + 8, len - 8);
            i += len;
        }
    }
    return 1; /* nc_image already orients TIFF. */
}

/* Orient the smaller raster after filtering. Reflections and half turns
   are in place; exchange axes into a new buffer only for values 5..8. */
static unsigned *photo_orient(unsigned *pixels, int w, int h, int o) {
    int swap = o >= 5;
    int flip_x = o == 2 || o == 3 || o == 7 || o == 8;
    int flip_y = o == 3 || o == 4 || o == 6 || o == 7;
    unsigned *out = swap ? malloc((size_t)w * h * sizeof *out) : pixels;
    if (!out) return NULL;
    for (int y = 0; y < h; ++y) {
        int j = flip_y ? h - 1 - y : y;
        for (int x = 0; x < w; ++x) {
            int i = flip_x ? w - 1 - x : x;
            int from = y * w + x;
            if (swap) out[i * h + j] = pixels[from];
            else if (from < j * w + i) {
                unsigned tmp = pixels[from];
                pixels[from] = pixels[j * w + i];
                pixels[j * w + i] = tmp;
            }
        }
    }
    return out;
}

/* Same source decoder, alpha-aware sRGB filter and EXIF handling as the
   photo tool. Crop using the original stride, without a second full raster. */
unsigned *nc_photo_thumbnail(const unsigned char *input, int bytes, int side) {
    unsigned *src = NULL;
    int w, h;
    if (side < 1 || side > 512 || !nc_image_decode(input, bytes, &src, &w, &h)) return NULL;
    int edge = w < h ? w : h;
    unsigned *center = src + (h - edge) / 2 * w + (w - edge) / 2;
    const unsigned one = 1;
    stbir_pixel_layout layout = *(const unsigned char *)&one ? STBIR_BGRA : STBIR_ARGB;
    unsigned *small = (unsigned *)stbir_resize_uint8_srgb((const unsigned char *)center,
        edge, edge, w * 4, NULL, side, side, 0, layout);
    nc_image_free(src);
    if (!small) return NULL;
    int orientation = photo_orientation(input, (size_t)bytes);
    if (orientation == 1) return small;
    unsigned *upright = photo_orient(small, side, side, orientation);
    if (upright != small) free(small);
    return upright;
}

void nc_photo_free(NcPhoto *photo) {
    if (photo) {
        nc_image_release(photo->data);
        free(photo);
    }
}

NcPhoto *nc_photo_convert(unsigned char *input, int bytes, int edge, int format) {
    if (!input || bytes <= 0 || bytes > NC_IMAGE_BYTES || edge < 0 || edge > 16384 ||
        format < 1 || format > 3) return NULL;
#ifdef NC_IMAGE_TERMINAL
    if (format == 3) return NULL;
#endif
    unsigned *source = NULL;
    int w, h;
    if (!nc_image_decode(input, bytes, &source, &w, &h)) return NULL;
    int width = w, height = h, longest = w > h ? w : h;
    unsigned *pixels = source;
    if (edge && edge < longest) {
        /* The decoder limits each dimension to 65535. Round once and
           preserve at least one pixel even on very thin panoramas. */
        width = (w * edge + longest / 2) / longest;
        height = (h * edge + longest / 2) / longest;
        if (!width) width = 1;
        if (!height) height = 1;
        /* nc_image uses straight 0xAARRGGBB. Let stb weight sRGB colours
           by alpha during filtering, then restore straight alpha. */
        const unsigned one = 1;
        stbir_pixel_layout layout = *(const unsigned char *)&one ? STBIR_BGRA : STBIR_ARGB;
        pixels = (unsigned *)stbir_resize_uint8_srgb((const unsigned char *)source,
            w, h, 0, NULL, width, height, 0, layout);
        nc_image_free(source);
        source = NULL;
        if (!pixels) return NULL;
    }
    int o = photo_orientation(input, (size_t)bytes);
    if (o != 1) {
        unsigned *upright = photo_orient(pixels, width, height, o);
        if (o >= 5) {
            if (source) nc_image_free(source);
            else free(pixels);
            if (!upright) return NULL;
            source = NULL;
            pixels = upright;
            int tmp = width;
            width = height;
            height = tmp;
        }
    }
    unsigned char *data = NULL;
    int size;
#ifdef NC_IMAGE_TERMINAL
    if (format == 2)
        size = photo_jpeg(pixels, width, height, &data);
    else
#endif
        size = nc_image_encode(format == 1 ? ".png" : format == 2 ? ".jpg" : ".webp",
                               pixels, width, height, &data);
    if (source) nc_image_free(source);
    else free(pixels);
    if (size <= 0) return NULL;
    NcPhoto *result = malloc(sizeof *result);
    if (!result) {
        nc_image_release(data);
        return NULL;
    }
    *result = (NcPhoto){w, h, width, height, data, size};
    return result;
}
