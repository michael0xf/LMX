#ifndef NC_IMAGE_TIFF_H
#define NC_IMAGE_TIFF_H

#include <tiffio.h>

/* Portable primitives for libtiff. Do not link tif_unix.c or tif_win32.c:
   Commander owns the file and only passes a bounded memory window here. */
TIFFErrorHandler _TIFFwarningHandler = NULL;
TIFFErrorHandler _TIFFerrorHandler = NULL;
void *_TIFFmalloc(tmsize_t n) { return n > 0 ? malloc((size_t)n) : NULL; }
void *_TIFFcalloc(tmsize_t n, tmsize_t s) {
    return n > 0 && s > 0 ? calloc((size_t)n, (size_t)s) : NULL;
}
void *_TIFFrealloc(void *p, tmsize_t n) { return n > 0 ? realloc(p, (size_t)n) : NULL; }
void _TIFFfree(void *p) { free(p); }
void _TIFFmemset(void *p, int v, tmsize_t n) { memset(p, v, (size_t)n); }
void _TIFFmemcpy(void *d, const void *s, tmsize_t n) { memcpy(d, s, (size_t)n); }
int _TIFFmemcmp(const void *a, const void *b, tmsize_t n) { return memcmp(a, b, (size_t)n); }

typedef struct {
    const unsigned char *input;
    unsigned char *output;
    size_t size, pos, capacity;
    int failed;
} NcTiff;

static tmsize_t nc_tiff_read(thandle_t handle, void *dst, tmsize_t bytes) {
    NcTiff *m = (NcTiff *)handle;
    if (bytes < 0) return -1;
    if (!bytes || m->pos >= m->size) return 0;
    if ((size_t)bytes > m->size - m->pos) bytes = (tmsize_t)(m->size - m->pos);
    memcpy(dst, (m->input ? m->input : m->output) + m->pos, (size_t)bytes);
    m->pos += (size_t)bytes;
    return bytes;
}

static tmsize_t nc_tiff_write(thandle_t handle, void *src, tmsize_t bytes) {
    NcTiff *m = (NcTiff *)handle;
    if (m->input || bytes < 0 || (size_t)bytes > NC_IMAGE_BYTES - m->pos) return -1;
    if (!bytes) return 0;
    size_t end = m->pos + (size_t)bytes;
    if (end > m->capacity) {
        size_t cap = m->capacity ? m->capacity : 4096;
        while (cap < end) cap = cap > NC_IMAGE_BYTES / 2 ? NC_IMAGE_BYTES : cap * 2;
        unsigned char *p = realloc(m->output, cap);
        if (!p) return -1;
        m->output = p;
        m->capacity = cap;
    }
    if (m->size < m->pos) memset(m->output + m->size, 0, m->pos - m->size);
    memcpy(m->output + m->pos, src, (size_t)bytes);
    m->pos = end;
    if (m->size < end) m->size = end;
    return bytes;
}

static toff_t nc_tiff_seek(thandle_t handle, toff_t off, int from) {
    NcTiff *m = (NcTiff *)handle;
    const size_t limit = m->input ? m->size : NC_IMAGE_BYTES;
    /* libtiff uses unsigned offsets, including for negative relative seeks. */
    if (from == SEEK_CUR) off += m->pos;
    else if (from == SEEK_END) off += m->size;
    else if (from != SEEK_SET) return (toff_t)-1;
    if (off > limit) return (toff_t)-1;
    m->pos = (size_t)off;
    return off;
}

static int nc_tiff_close(thandle_t handle) { (void)handle; return 0; }
static toff_t nc_tiff_size(thandle_t handle) { return ((NcTiff *)handle)->size; }

static int nc_tiff_error(TIFF *t, void *data, const char *module, const char *msg, va_list ap) {
    (void)t; (void)module; (void)msg; (void)ap;
    ((NcTiff *)data)->failed = 1;
    return 1;
}

static TIFF *nc_tiff_open(NcTiff *m) {
    TIFFOpenOptions *opts = TIFFOpenOptionsAlloc();
    if (!opts) return NULL;
    TIFFOpenOptionsSetMaxSingleMemAlloc(opts, NC_IMAGE_BYTES);
    TIFFOpenOptionsSetMaxCumulatedMemAlloc(opts, NC_IMAGE_BYTES);
    TIFFOpenOptionsSetErrorHandlerExtR(opts, nc_tiff_error, m);
    TIFF *t = TIFFClientOpenExt("memory", m->input ? "rm" : "wl", (thandle_t)m,
                                nc_tiff_read, nc_tiff_write, nc_tiff_seek,
                                nc_tiff_close, nc_tiff_size, NULL, NULL, opts);
    TIFFOpenOptionsFree(opts);
    return t;
}

static unsigned nc_tiff_channel(unsigned v, unsigned a) {
    if (a == 255 || !a) return v;
    return v >= a ? 255 : (v * 255 + a / 2) / a;
}

static int nc_tiff_raster(TIFF *t, unsigned *dst, uint32_t w, uint32_t h, uint16_t orientation) {
    uint16_t bits, samples, planar, photo, extras, *type;
    /* Read straight RGBA scanlines directly. The generic reader would
       premultiply, losing RGB under zero alpha and rounding partial alpha. */
    if (!TIFFIsTiled(t) &&
        TIFFGetFieldDefaulted(t, TIFFTAG_BITSPERSAMPLE, &bits) && bits == 8 &&
        TIFFGetFieldDefaulted(t, TIFFTAG_SAMPLESPERPIXEL, &samples) && samples == 4 &&
        TIFFGetFieldDefaulted(t, TIFFTAG_PLANARCONFIG, &planar) && planar == PLANARCONFIG_CONTIG &&
        TIFFGetField(t, TIFFTAG_PHOTOMETRIC, &photo) && photo == PHOTOMETRIC_RGB &&
        TIFFGetField(t, TIFFTAG_EXTRASAMPLES, &extras, &type) &&
        extras == 1 && type[0] == EXTRASAMPLE_UNASSALPHA &&
        TIFFScanlineSize(t) == (tmsize_t)w * 4) {
        for (uint32_t y = 0; y < h; ++y) {
            unsigned *row = dst + y * w;
            if (TIFFReadScanline(t, row, y, 0) != 1) return 0;
            for (uint32_t x = 0; x < w; ++x) {
                const unsigned char *p = (const unsigned char *)(row + x);
                row[x] = (unsigned)p[3] << 24 | p[0] << 16 | p[1] << 8 | p[2];
            }
        }
        return 1;
    }
    if (!TIFFReadRGBAImageOriented(t, w, h, dst, orientation, 1)) return 0;
    for (uint32_t i = 0; i < w * h; ++i) {
        const unsigned p = dst[i], a = TIFFGetA(p);
        dst[i] = a << 24 | nc_tiff_channel(TIFFGetR(p), a) << 16 |
                 nc_tiff_channel(TIFFGetG(p), a) << 8 | nc_tiff_channel(TIFFGetB(p), a);
    }
    return 1;
}

static int nc_tiff_decode(const unsigned char *input, int bytes, int page, int *pages,
                          unsigned **pixels, int *width, int *height) {
    NcTiff m = {0};
    uint32_t w, h;
    uint16_t orientation;
    unsigned *dst = NULL;
    int ok = 0;
    if (!input || bytes < 8 || bytes > NC_IMAGE_BYTES || page < 0) return 0;
    m.input = input;
    m.size = (size_t)bytes;
    TIFF *t = nc_tiff_open(&m);
    if (!t) return 0;
    tdir_t n = TIFFNumberOfDirectories(t);
    if (m.failed || (tdir_t)page >= n || (page && !TIFFSetDirectory(t, (tdir_t)page)) ||
        !TIFFGetField(t, TIFFTAG_IMAGEWIDTH, &w) || !TIFFGetField(t, TIFFTAG_IMAGELENGTH, &h) ||
        w > INT_MAX || h > INT_MAX || !within_limits((int)w, (int)h) ||
        !TIFFGetFieldDefaulted(t, TIFFTAG_ORIENTATION, &orientation)) goto done;
    size_t size = (size_t)w * h * sizeof(*dst);
    dst = new_block(size);
    if (!dst || !nc_tiff_raster(t, dst, w, h, orientation) || m.failed) goto done;
    /* Orient after decoding. Orientations 5..8 also exchange the axes. */
    if (orientation != ORIENTATION_TOPLEFT) {
        unsigned *upright = new_block(size);
        if (!upright) goto done;
        int swap = orientation >= ORIENTATION_LEFTTOP;
        int flip_x = orientation == 2 || orientation == 3 || orientation == 7 || orientation == 8;
        int flip_y = orientation == 3 || orientation == 4 || orientation == 6 || orientation == 7;
        for (uint32_t y = 0; y < h; ++y) {
            for (uint32_t x = 0; x < w; ++x) {
                uint32_t i = flip_x ? w - 1 - x : x;
                uint32_t j = flip_y ? h - 1 - y : y;
                upright[swap ? i * h + j : j * w + i] = dst[y * w + x];
            }
        }
        release_block(dst);
        dst = upright;
        if (swap) { uint32_t tmp = w; w = h; h = tmp; }
    }
    ok = 1;
done:
    TIFFClose(t);
    if (!ok || m.failed) {
        release_block(dst);
        return 0;
    }
    *pixels = dst;
    *width = (int)w;
    *height = (int)h;
    if (pages) *pages = (int)n;
    return 1;
}

static int nc_tiff_encode(const unsigned *pixels, int w, int h, unsigned char **out) {
    NcTiff m = {0};
    uint16_t extra = EXTRASAMPLE_UNASSALPHA;
    unsigned char *row = NULL;
    int ok = 0;
    if (!out || !pixels || !within_limits(w, h)) return 0;
    TIFF *t = nc_tiff_open(&m);
    if (!t) { free(m.output); return 0; }
    if (!TIFFSetField(t, TIFFTAG_IMAGEWIDTH, (uint32_t)w) ||
        !TIFFSetField(t, TIFFTAG_IMAGELENGTH, (uint32_t)h) ||
        !TIFFSetField(t, TIFFTAG_BITSPERSAMPLE, 8) ||
        !TIFFSetField(t, TIFFTAG_SAMPLESPERPIXEL, 4) ||
        !TIFFSetField(t, TIFFTAG_PHOTOMETRIC, PHOTOMETRIC_RGB) ||
        !TIFFSetField(t, TIFFTAG_PLANARCONFIG, PLANARCONFIG_CONTIG) ||
        !TIFFSetField(t, TIFFTAG_EXTRASAMPLES, 1, &extra) ||
        !TIFFSetField(t, TIFFTAG_COMPRESSION, COMPRESSION_ADOBE_DEFLATE) ||
        !TIFFSetField(t, TIFFTAG_PREDICTOR, PREDICTOR_HORIZONTAL) ||
        !TIFFSetField(t, TIFFTAG_ROWSPERSTRIP, TIFFDefaultStripSize(t, 0))) goto done;
    row = malloc((size_t)w * 4);
    if (!row) goto done;
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            unsigned p = pixels[y * w + x];
            row[4*x] = (unsigned char)(p >> 16);
            row[4*x+1] = (unsigned char)(p >> 8);
            row[4*x+2] = (unsigned char)p;
            row[4*x+3] = (unsigned char)(p >> 24);
        }
        if (TIFFWriteScanline(t, row, (uint32_t)y, 0) != 1) goto done;
    }
    ok = TIFFWriteDirectory(t);
done:
    free(row);
    TIFFClose(t);
    if (!ok || m.failed || !m.size) {
        free(m.output);
        return 0;
    }
    *out = m.output;
    return (int)m.size;
}

#endif
