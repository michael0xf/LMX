/* Exercise the public image API and both ownership conventions. No SDL,
   fixtures on disk, optional PDF/SVG renderer or test framework required. */
#include "image.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { W = 17, H = 13 }; /* Non-square. PBM needs three bytes per row. */
enum { RGBA, RGB, WHITE, GRAY, MONO, LOSSY };
/* A successful decode alone would miss a writer returning PNG for every suffix. */
typedef struct { const char *ext; int mode; const char *magic; int size; } Format;
#define FORMAT(ext, mode, magic) {ext, mode, magic, sizeof(magic) - 1}
static const Format formats[] = {
    FORMAT(".png", RGBA, "\211PNG"), FORMAT(".bmp", RGBA, "BM"),
    FORMAT(".tga", RGBA, "\0\0\012"), FORMAT(".qoi", RGBA, "qoif"),
    FORMAT(".webp", RGBA, "RIFF"), FORMAT(".pam", RGBA, "P7"),
    FORMAT(".tif", RGBA, "II*\0"), FORMAT(".tiff", RGBA, "II*\0"),
    FORMAT(".ico", RGBA, "\0\0\1\0"), FORMAT(".svg", RGBA, "<svg"),
    FORMAT(".psd", RGB, "8BPS"), FORMAT(".ppm", WHITE, "P6"),
    FORMAT(".pnm", WHITE, "P6"), FORMAT(".pdf", WHITE, "%PDF-"),
    FORMAT(".pgm", GRAY, "P5"), FORMAT(".pbm", MONO, "P4"),
    FORMAT(".jpg", LOSSY, "\xff\xd8"), FORMAT(".jpeg", LOSSY, "\xff\xd8"),
    FORMAT(".jpe", LOSSY, "\xff\xd8"), FORMAT(".gif", LOSSY, "GIF"),
    FORMAT(".hdr", LOSSY, "#?RADIANCE")
};
#undef FORMAT

static int reject_page(const unsigned char *file, int size, int index) {
    int pages = -1, w = -1, h = -1;
    unsigned sentinel = 42, *pixels = &sentinel;
    int rc = nc_image_decode_page(file, size, index, &pages, &pixels, &w, &h);
    if (pixels && pixels != &sentinel) nc_image_free(pixels);
    return !rc && !pixels && !pages && !w && !h;
}

static int reject_write(const char *ext, const unsigned *pixels, int w, int h) {
    unsigned char sentinel = 42, *file = &sentinel;
    int n = nc_image_encode(ext, pixels, w, h, &file);
    if (file && file != &sentinel) nc_image_release(file);
    return !n && !file;
}

static int matches(unsigned actual, unsigned expected, int mode) {
    if (mode != LOSSY) return actual == expected;
    if ((actual >> 24) != 255) return 0;
    for (int i = 0; i < 24; i += 8)
        if (abs((int)((actual >> i) & 255) - (int)((expected >> i) & 255)) > 24) return 0;
    return 1;
}

#include "image_pdf_check.h"

static int roundtrip(const Format *fmt) {
    const char *ext = fmt->ext;
    int mode = fmt->mode;
    /* Boundaries on JPEG block edges. The last two samples also exercise
       invisible RGB and the white background of RGB-only output. */
    static const unsigned colors[] = {0xffff0000u, 0xff00ff00u, 0xff0000ffu, 0xffffffffu};
    static const unsigned gray[] = {76, 150, 29, 255};
    unsigned src[W*H], expected[W*H], *pixels = NULL;
    unsigned char *file = NULL;
    int ok = 0, pages, w, h;
    for (int i = 0; i < W*H; ++i) {
        int k = (i % W >= 8) + 2 * (i / W >= 8);
        src[i] = expected[i] = colors[k];
        if (mode == GRAY) expected[i] = 0xff000000u | gray[k] * 0x010101u;
        if (mode == MONO) expected[i] = gray[k] < 128 ? 0xff000000u : 0xffffffffu;
    }
    if (mode == RGBA || mode == WHITE) {
        src[W*H-2] = 0x00010203u;
        src[W*H-1] = 0x80ff0000u;
        expected[W*H-2] = mode == WHITE ? 0xffffffffu : src[W*H-2];
        expected[W*H-1] = mode == WHITE ? 0xffff7f7fu : src[W*H-1];
    }
    int n = nc_image_encode(ext, src, W, H, &file);
    if (n < fmt->size || n > NC_IMAGE_BYTES || !file || memcmp(file, fmt->magic, fmt->size)) goto done;
    if (nc_image_decode_page(file, n, 0, &pages, &pixels, &w, &h) != 1 ||
        !pixels || pages != 1 || w != W || h != H) goto done;
    for (int i = 0; i < W*H; ++i) {
        if (!matches(pixels[i], expected[i], mode)) {
            fprintf(stderr, "%s pixel (%d,%d): %08x, expected %08x\n",
                    ext, i % W, i / W, pixels[i], expected[i]);
            goto done;
        }
    }
    /* The encoder must accept the actual output of every decoder. */
    for (size_t i=0; i<sizeof formats/sizeof formats[0]; ++i) {
        unsigned char *copy=NULL;
        unsigned *restored=NULL;
        int cw, ch;
        int size=nc_image_encode(formats[i].ext, pixels, w, h, &copy);
        int good=size>=formats[i].size && copy && !memcmp(copy, formats[i].magic, formats[i].size) &&
                 nc_image_decode(copy, size, &restored, &cw, &ch)==1 && restored && cw==w && ch==h;
        nc_image_free(restored);
        nc_image_release(copy);
        if (!good) {
            fprintf(stderr, "Conversion failed for %s to %s\n", ext, formats[i].ext);
            goto done;
        }
    }
    if (!reject_page(file, n, -1) || !reject_page(file, n, 1)) goto done;
    nc_image_free(pixels);
    pixels = NULL;
    ok = nc_image_decode(file, n, &pixels, &w, &h) == 1 && pixels && w == W && h == H &&
         matches(pixels[0], expected[0], mode);
done:
    nc_image_free(pixels);
    nc_image_release(file);
    if (!ok) fprintf(stderr, "Round trip failed for %s (%d bytes)\n", ext, n);
    return ok;
}

/* Independent little-endian TIFF fixture. Two directories of 102 bytes
   follow the 8-byte header. Each page contains one grayscale pixel. */
#define ENTRY(tag, type, value) tag & 255, tag >> 8, type,0, 1,0,0,0, value,0,0,0
#define IFD(offset, next) 8,0, ENTRY(256,3,1), ENTRY(257,3,1), ENTRY(258,3,8), \
    ENTRY(259,3,1), ENTRY(262,3,1), ENTRY(273,4,offset), ENTRY(278,4,1), \
    ENTRY(279,4,1), next,0,0,0
static const unsigned char two_pages[] = {
    'I','I',42,0,8,0,0,0, IFD(212,110), IFD(213,0), 0x11,0xdd
};
#undef IFD
#undef ENTRY

static int multipage(void) {
    for (int page = 0; page < 2; ++page) {
        int pages, w, h;
        unsigned *pixels = NULL;
        int ok = nc_image_decode_page(two_pages, sizeof two_pages, page, &pages, &pixels, &w, &h) == 1 &&
                 pages == 2 && w == 1 && h == 1 && pixels &&
                 pixels[0] == (page ? 0xffddddddu : 0xff111111u);
        nc_image_free(pixels);
        if (!ok) return 0;
    }
    return reject_page(two_pages, sizeof two_pages, 2) &&
           reject_page(two_pages, sizeof two_pages - 1, 1);
}

/* Only the first image has a graphic control extension. It displays red
   and marks palette index 0 transparent. The next image uses that index
   for opaque blue, with no delay or transparency of its own. */
static int gif_frame_controls(void) {
    static const unsigned char gif[] = {
        'G','I','F','8','9','a', 1,0,1,0,0x80,0,0, 0,0,255, 255,0,0,
        0x21,0xf9,4,5,10,0,0,0,
        0x2c,0,0,0,0,1,0,1,0,0, 2,2,0x4c,1,0,
        0x2c,0,0,0,0,1,0,1,0,0, 2,2,0x44,1,0, 0x3b
    };
    int w, h, *delays = NULL;
    unsigned **frames = NULL;
    int count = nc_gif_read(gif, sizeof gif, &w, &h, &frames, &delays);
    int ok = count == 2 && w == 1 && h == 1 && frames && delays &&
             frames[0][0] == 0xffff0000u && frames[1][0] == 0xff0000ffu &&
             delays[0] == 10 && delays[1] == 0;
    for (int i = 0; i < count; ++i) free(frames[i]);
    free(frames);
    free(delays);
    return ok;
}

int main(void) {
    if (!nc_pdf_check()) return 1;
    if (!gif_frame_controls()) {
        fprintf(stderr, "GIF frame inherited transparency or delay\n");
        return 1;
    }
    unsigned samples[257] = {0};
    int failed = 0;
    if (!reject_write(".unknown", samples, 1, 1) || !reject_write(".png", NULL, 1, 1) ||
        !reject_write(".png", samples, 0, 1) || !reject_write(".png", samples, 1, -1) ||
        !reject_write(".ico", samples, 257, 1) || !reject_write(".ico", samples, 1, 257) ||
        nc_image_encode(".png", samples, 1, 1, NULL)) {
        fprintf(stderr, "Invalid image write accepted or output not reset\n");
        return 1;
    }
    if (!multipage()) {
        fprintf(stderr, "TIFF page selection failed\n");
        return 1;
    }
    int count = (int)(sizeof formats / sizeof formats[0]);
    for (int i = 0; i < count; ++i)
        if (!roundtrip(&formats[i])) ++failed;
    if (failed) return 1;
    printf("Image round trips passed for %d suffixes, %d conversions, page selection and rejected writes\n", count, count*count);
    return 0;
}
