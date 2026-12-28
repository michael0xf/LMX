#ifndef NC_IMAGE_PDF_H
#define NC_IMAGE_PDF_H

#include <stdio.h>

/* Place one image at 144 pixels per inch. Keep the original RGB/Flate
   envelope byte-compatible with Paint 227-r3. For an unchanged JPEG only
   the PDF wrapper is new. Its DCT stream is the original file. */
#define NC_PDF_TAG "%PDF-1.4\n%\342\343\317\323\n%LMX-RGB "
typedef struct {
    char head[1024], tail[256];
    int begin, end;
} NcPdfLayout;

static int nc_pdf_layout(NcPdfLayout *p, int w, int h, int compressed, int jpeg) {
    /* Each pixel spans half a point. Format the decimal separator literally,
       even when the application uses a locale with a decimal comma. */
    char box[32], draw[72];
    int n = snprintf(box, sizeof box, "%d.%d %d.%d", w/2, (w%2)*5, h/2, (h%2)*5);
    if (n <= 0 || (size_t)n >= sizeof box) return 0;
    n = snprintf(draw, sizeof draw, "q %d.%d 0 0 %d.%d 0 0 cm /Im0 Do Q\n",
                 w/2, (w%2)*5, h/2, (h%2)*5);
    if (n <= 0 || (size_t)n >= sizeof draw) return 0;
    int offset[6];
    p->begin = 0;
#define NC_PDF_PART(index, ...) do { \
    size_t room = sizeof p->head - p->begin; \
    offset[index] = p->begin; \
    int count = snprintf(p->head + p->begin, room, __VA_ARGS__); \
    if (count <= 0 || (size_t)count >= room) return 0; \
    p->begin += count; \
} while (0)
    NC_PDF_PART(0, "%s%05d %05d %08d\n", jpeg ? "%PDF-1.4\n%\342\343\317\323\n%LMX-JPEG " : NC_PDF_TAG, w, h, compressed);
    NC_PDF_PART(1, "1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n");
    NC_PDF_PART(2, "2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n");
    NC_PDF_PART(3, "3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %s] "
                   "/Resources << /XObject << /Im0 5 0 R >> >> /Contents 4 0 R >>\nendobj\n", box);
    NC_PDF_PART(4, "4 0 obj\n<< /Length %d >>\nstream\n%sendstream\nendobj\n", n, draw);
    NC_PDF_PART(5, "5 0 obj\n<< /Type /XObject /Subtype /Image /Width %d /Height %d "
                   "/ColorSpace /%s /BitsPerComponent 8 /Filter /%s "
                   "/Length %08d >>\nstream\n", w, h,
                   jpeg==1 ? "DeviceGray" : "DeviceRGB", jpeg ? "DCTDecode" : "FlateDecode", compressed);
#undef NC_PDF_PART
    const char close[] = "\nendstream\nendobj\n";
    int xref = p->begin + compressed + (int)sizeof close - 1;
    p->end = snprintf(p->tail, sizeof p->tail,
                      "%sxref\n0 6\n0000000000 65535 f \n"
                      "%010d 00000 n \n%010d 00000 n \n%010d 00000 n \n"
                      "%010d 00000 n \n%010d 00000 n \n"
                      "trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n",
                      close, offset[1], offset[2], offset[3], offset[4], offset[5], xref);
    return p->end > 0 && (size_t)p->end < sizeof p->tail;
}

/* stb reports both RGB and CMYK JPEG as three display components.
   Consult the actual frame header before declaring a PDF colour space. */
static int nc_pdf_jpeg_components(const NcImageJpeg *jpeg,int w,int h) {
    const unsigned char *p=jpeg->data;
    int n=jpeg->size;
    if (n<12 || p[0]!=255 || p[1]!=216 || p[n-2]!=255 || p[n-1]!=217) return 0;
    for (int i=2;i<n;) {
        if (p[i]!=255) return 0;
        while (i<n && p[i]==255) ++i;
        if (n-i<3) return 0;
        int marker=p[i++];
        if (marker==0xda || marker==0xd9) return 0;
        int len=p[i]*256+p[i+1];
        if (len<2 || len>n-i) return 0;
        if (marker>=0xc0 && marker<=0xc2) {
            if (len<8 || p[i+2]!=8 || p[i+3]*256+p[i+4]!=h || p[i+5]*256+p[i+6]!=w ||
                len!=8+3*p[i+7]) return 0;
            return p[i+7];
        }
        i+=len;
    }
    return 0;
}

static int nc_pdf_wrap(const NcImageJpeg *jpeg,int w,int h,int components,unsigned char **out) {
    NcPdfLayout layout;
    if (!nc_pdf_layout(&layout,w,h,jpeg->size,components)) return 0;
    int n=layout.begin+jpeg->size+layout.end;
    if (n>NC_IMAGE_BYTES) return 0;
    unsigned char *p=malloc(n);
    if (!p) return 0;
    memcpy(p,layout.head,layout.begin);
    memcpy(p+layout.begin,jpeg->data,jpeg->size);
    memcpy(p+layout.begin+jpeg->size,layout.tail,layout.end);
    *out=p;
    return n;
}

static int nc_pdf_encode(const unsigned *pixels, int w, int h, unsigned char **out) {
    if (!out) return 0;
    *out = NULL;
    NcPdfLayout p;
    if (!pixels || !within_limits(w, h) || !nc_pdf_layout(&p, w, h, 0, 0)) return 0;
    size_t size = 3u * w * h;
    size_t cap = size + size/16 + 4096;
    if (cap > NC_IMAGE_BYTES) cap = NC_IMAGE_BYTES;
    unsigned char *rgb = malloc(size);
    if (!rgb) return 0;
    for (int i = 0; i < w*h; ++i) {
        unsigned pixel = pixels[i], a = pixel >> 24;
        for (int c = 0; c < 3; ++c) {
            unsigned channel = (pixel >> (16 - 8*c)) & 255;
            rgb[3*i+c] = (unsigned char)((a*channel + (255-a)*255 + 127) / 255);
        }
    }
    unsigned char *file = malloc(cap);
    if (!file) { free(rgb); return 0; }
    /* Both length fields are fixed-width. Write into the final stream. */
    int start = p.begin;
    size_t written = tdefl_compress_mem_to_mem(file + start, cap - start, rgb, size,
                                               TDEFL_WRITE_ZLIB_HEADER | TDEFL_DEFAULT_MAX_PROBES);
    free(rgb);
    if (!written || !nc_pdf_layout(&p, w, h, (int)written, 0) ||
        p.begin != start || written + p.begin + p.end > cap) {
        free(file);
        return 0;
    }
    memcpy(file, p.head, p.begin);
    memcpy(file + p.begin + written, p.tail, p.end);
    int length = p.begin + (int)written + p.end;
    unsigned char *small = realloc(file, (size_t)length);
    *out = small ? small : file;
    return length;
}

static int nc_pdf_digits(const unsigned char *s, int n) {
    int value = 0;
    for (int i = 0; i < n; ++i) {
        if (s[i] < '0' || s[i] > '9') return 0;
        value = 10 * value + s[i] - '0';
    }
    return value;
}

/* Recognise the exact envelope only. Never use offsets, object numbers,
   stream filters or drawing instructions supplied by an arbitrary PDF. */
static int nc_pdf_own(const unsigned char *input, int bytes, NcPdfLayout *p,
                      int *w, int *h, int *length) {
    const int tag = (int)sizeof NC_PDF_TAG - 1;
    if (bytes < tag + 20 || memcmp(input, NC_PDF_TAG, tag)) return 0;
    *w = nc_pdf_digits(input + tag, 5);
    *h = nc_pdf_digits(input + tag + 6, 5);
    *length = nc_pdf_digits(input + tag + 12, 8);
    return within_limits(*w, *h) && *length && *length < bytes &&
           nc_pdf_layout(p, *w, *h, *length, 0) && p->begin + *length + p->end == bytes &&
           !memcmp(input, p->head, p->begin) &&
           !memcmp(input + p->begin + *length, p->tail, p->end);
}

#if defined(NC_SYSTEM_RENDERERS) && defined(__linux__) && !defined(NC_PDF_NO_RENDERER)
#include <dlfcn.h>
/* The distribution includes no Poppler or Cairo binaries. Resolve the
   public C interfaces from the installed Poppler GLib library and its
   dependencies. GTypes outlive a document, so keep the module resident.
   Only the decoder worker enters this function. */
static int nc_pdf_render(const unsigned char *input, int bytes, int page, int *pages,
                         unsigned **pixels, int *width, int *height) {
    static void *lib;
    if (!lib) lib = dlopen("libpoppler-glib.so.8", RTLD_NOW | RTLD_LOCAL);
    if (!lib) return -1;
#define NC_PDF_LOAD(ret, name, args) \
    ret (*name) args; do { \
        void *sym = dlsym(lib, #name); \
        if (!sym || sizeof name != sizeof sym) return -1; \
        memcpy(&name, &sym, sizeof name); \
    } while (0)
    NC_PDF_LOAD(void *, g_bytes_new_static, (const void *, size_t));
    NC_PDF_LOAD(void, g_bytes_unref, (void *));
    NC_PDF_LOAD(void, g_object_unref, (void *));
    NC_PDF_LOAD(void *, poppler_document_new_from_bytes, (void *, const char *, void **));
    NC_PDF_LOAD(int, poppler_document_get_n_pages, (void *));
    NC_PDF_LOAD(void *, poppler_document_get_page, (void *, int));
    NC_PDF_LOAD(void, poppler_page_get_size, (void *, double *, double *));
    NC_PDF_LOAD(void, poppler_page_render, (void *, void *));
    NC_PDF_LOAD(void *, cairo_image_surface_create_for_data, (unsigned char *, int, int, int, int));
    NC_PDF_LOAD(int, cairo_surface_status, (void *));
    NC_PDF_LOAD(void, cairo_surface_flush, (void *));
    NC_PDF_LOAD(void, cairo_surface_destroy, (void *));
    NC_PDF_LOAD(void *, cairo_create, (void *));
    NC_PDF_LOAD(void, cairo_scale, (void *, double, double));
    NC_PDF_LOAD(int, cairo_status, (void *));
    NC_PDF_LOAD(void, cairo_destroy, (void *));
#undef NC_PDF_LOAD
    void *buffer = g_bytes_new_static(input, (size_t)bytes);
    if (!buffer) return 0;
    void *doc = poppler_document_new_from_bytes(buffer, NULL, NULL);
    g_bytes_unref(buffer);
    if (!doc) return 0;
    int ok = 0;
    int count = poppler_document_get_n_pages(doc);
    void *sheet = page < count ? poppler_document_get_page(doc, page) : NULL;
    if (!sheet) goto finish;
    double pw = 0, ph = 0;
    poppler_page_get_size(sheet, &pw, &ph);
    /* Cairo image surfaces have a signed 16-bit dimension limit. Test
       finite, positive sizes before converting from points to pixels. */
    if (!(pw > 0 && ph > 0 && pw <= 16383.5 && ph <= 16383.5)) goto finish;
    int w = (int)(pw*2), h = (int)(ph*2);
    w += w < pw*2;
    h += h < ph*2;
    if (!within_limits(w, h)) goto finish;
    size_t size = 4u*w*h;
    unsigned *data = new_block(size);
    if (!data) goto finish;
    memset(data, 255, size);
    /* CAIRO_FORMAT_RGB24 is native-endian 0x00RRGGBB with unused high byte. */
    void *surface = cairo_image_surface_create_for_data((unsigned char *)data, 1, w, h, 4*w);
    void *cr = cairo_create(surface);
    if (!cairo_status(cr) && !cairo_surface_status(surface)) {
        cairo_scale(cr, 2.0, 2.0);
        poppler_page_render(sheet, cr);
        cairo_surface_flush(surface);
        ok = !cairo_status(cr) && !cairo_surface_status(surface);
    }
    cairo_destroy(cr);
    cairo_surface_destroy(surface);
    if (ok) {
        for (int i = 0; i < w*h; ++i) data[i] |= 0xff000000u;
        *pixels = data;
        *width = w;
        *height = h;
        *pages = count;
    } else release_block(data);
finish:
    if (sheet) g_object_unref(sheet);
    g_object_unref(doc);
    return ok;
}
#endif

static int nc_pdf_decode(const unsigned char *input, int bytes, int page, int *pages,
                         unsigned **pixels, int *width, int *height, NcImageJpeg *original) {
    if (!input || bytes < 8 || bytes > NC_IMAGE_BYTES || page < 0 ||
        !pixels || !pages || !width || !height || memcmp(input, "%PDF-", 5)) return 0;
    NcPdfLayout p;
    int w, h, length;
    if (!nc_pdf_own(input, bytes, &p, &w, &h, &length)) {
        *pages=0;
        if (nc_pdf_scan(input,bytes,page,pages,pixels,width,height,original)) return 1;
        if (*pages && page>=*pages) return 0;
#if defined(NC_SYSTEM_RENDERERS) && defined(__linux__) && !defined(NC_PDF_NO_RENDERER)
        return nc_pdf_render(input, bytes, page, pages, pixels, width, height);
#else
        return -1;
#endif
    }
    if (page != 0) return 0;
    unsigned *data = new_block(4u*w*h);
    if (!data) return 0;
    unsigned char *rgb = (unsigned char *)data;
    tinfl_decompressor reader;
    tinfl_init(&reader);
    size_t n = (size_t)length, size = 3u*w*h;
    tinfl_status result = tinfl_decompress(&reader, input+p.begin, &n, rgb, rgb, &size,
        TINFL_FLAG_PARSE_ZLIB_HEADER | TINFL_FLAG_USING_NON_WRAPPING_OUTPUT_BUF);
    if (result != TINFL_STATUS_DONE || n != (size_t)length || size != 3u*w*h) {
        release_block(data);
        return 0;
    }
    /* Expand backwards in the same buffer. */
    for (int i = w*h; i-- > 0;)
        data[i] = 0xff000000u | (unsigned)rgb[3*i] << 16 | (unsigned)rgb[3*i+1] << 8 | rgb[3*i+2];
    *pixels = data;
    *width = w;
    *height = h;
    *pages = 1;
    return 1;
}
#undef NC_PDF_TAG
#endif
