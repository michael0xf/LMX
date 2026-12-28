#ifndef NC_IMAGE_SVG_H
#define NC_IMAGE_SVG_H

#include <stdio.h>

/* SVG retains a raster from Paint as one embedded PNG. Match only the
   complete envelope we write, so edited drawings go to the SVG renderer. */
#define NC_SVG_START "<svg width=\"%d\" height=\"%d\" "
#define NC_SVG_END "\"/>\n</svg>\n"

static int nc_svg_header(char *header, size_t cap, int w, int h) {
    int n = snprintf(header, cap, NC_SVG_START
        "viewBox=\"0 0 %d %d\" xmlns=\"http://www.w3.org/2000/svg\" "
        "xmlns:xlink=\"http://www.w3.org/1999/xlink\">\n"
        "<image width=\"%d\" height=\"%d\" xlink:href=\"data:image/png;base64,",
        w, h, w, h, w, h);
    return n > 0 && (size_t)n < cap ? n : 0;
}

static int nc_svg_encode(const unsigned *pixels, int w, int h, unsigned char **out) {
    static const char alphabet[] =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    if (!out) return 0;
    *out = NULL;
    if (!pixels || !within_limits(w, h)) return 0;
    char header[256];
    int start = nc_svg_header(header, sizeof header, w, h);
    if (!start) return 0;
    unsigned char *png = NULL;
    int n = nc_png_encode(pixels, w, h, &png);
    if (n <= 0) return 0;
    size_t bytes = start + 4u*((n+2)/3) + sizeof NC_SVG_END - 1;
    unsigned char *file = bytes <= NC_IMAGE_BYTES ? malloc(bytes) : NULL;
    if (!file) { free(png); return 0; }
    memcpy(file, header, start);
    unsigned char *p = file + start;
    for (int i = 0; i < n; i += 3) {
        unsigned v = (unsigned)png[i] << 16;
        if (i+1 < n) v |= png[i+1] << 8;
        if (i+2 < n) v |= png[i+2];
        *p++ = alphabet[v >> 18];
        *p++ = alphabet[v >> 12 & 63];
        *p++ = i+1 < n ? alphabet[v >> 6 & 63] : '=';
        *p++ = i+2 < n ? alphabet[v & 63] : '=';
    }
    free(png);
    memcpy(p, NC_SVG_END, sizeof NC_SVG_END - 1);
    *out = file;
    return (int)bytes;
}

static int nc_svg_read_png(const unsigned char *p, int n, int w, int h,
                           unsigned **pixels, int *width, int *height) {
    if (n < 32 || n % 4) return 0;
    unsigned char *png = new_block(3u*(n/4));
    if (!png) return 0;
    int count = 0, bits = 0, ok = 0;
    unsigned v = 0;
    if (p[n-1] == '=') --n;
    if (p[n-1] == '=') --n;
    for (int i = 0; i < n; ++i) {
        int c = p[i];
        if (c >= 'A' && c <= 'Z') c -= 'A';
        else if (c >= 'a' && c <= 'z') c = c - 'a' + 26;
        else if (c >= '0' && c <= '9') c = c - '0' + 52;
        else if (c == '+') c = 62;
        else if (c == '/') c = 63;
        else goto finish;
        v = (v << 6) | (unsigned)c;
        bits += 6;
        if (bits >= 8) {
            bits -= 8;
            png[count++] = (unsigned char)(v >> bits);
        }
    }
    /* Re-enter only for PNG. No nested SVG or other image dispatch. */
    if (!(v & ((1u << bits) - 1)) && count >= 24 &&
        !memcmp(png, "\211PNG\r\n\032\n\0\0\0\015IHDR", 16) &&
        be32(png+16) == (unsigned)w && be32(png+20) == (unsigned)h &&
        nc_image_decode(png, count, pixels, width, height)) {
        /* The nested call detached the allocation. The caller will
           transfer it out of the worker's budget once more on success. */
        used += ((Block *)*pixels - 1)->total;
        ok = 1;
    }
finish:
    release_block(png);
    return ok;
}

#if defined(__linux__) && !defined(NC_SVG_NO_RENDERER)
#include <dlfcn.h>
typedef struct { double x, y, width, height; } NcSvgRect;

static int nc_svg_render(const unsigned char *input, int bytes,
                         unsigned **pixels, int *width, int *height) {
    /* Memory-only source with no base URI. librsvg can resolve internal
       references and data URIs, but cannot open adjacent files or URLs.
       Keep the GLib module loaded for the lifetime of its registered types. */
    static void *lib;
    if (!lib) lib = dlopen("librsvg-2.so.2", RTLD_NOW | RTLD_LOCAL);
    if (!lib) return -2;
#define NC_SVG_LOAD(ret, name, args) \
    ret (*name) args; do { \
        void *sym = dlsym(lib, #name); \
        if (!sym || sizeof name != sizeof sym) return -2; \
        memcpy(&name, &sym, sizeof name); \
    } while (0)
    NC_SVG_LOAD(void *, rsvg_handle_new_from_data, (const unsigned char *, size_t, void **));
    NC_SVG_LOAD(void, rsvg_handle_set_dpi, (void *, double));
    NC_SVG_LOAD(int, rsvg_handle_get_intrinsic_size_in_pixels, (void *, double *, double *));
    NC_SVG_LOAD(void, rsvg_handle_get_intrinsic_dimensions,
                (void *, int *, void *, int *, void *, int *, NcSvgRect *));
    NC_SVG_LOAD(int, rsvg_handle_render_document, (void *, void *, const NcSvgRect *, void **));
    NC_SVG_LOAD(void, g_object_unref, (void *));
    NC_SVG_LOAD(void *, cairo_image_surface_create_for_data, (unsigned char *, int, int, int, int));
    NC_SVG_LOAD(int, cairo_surface_status, (void *));
    NC_SVG_LOAD(void, cairo_surface_flush, (void *));
    NC_SVG_LOAD(void, cairo_surface_destroy, (void *));
    NC_SVG_LOAD(void *, cairo_create, (void *));
    NC_SVG_LOAD(int, cairo_status, (void *));
    NC_SVG_LOAD(void, cairo_destroy, (void *));
#undef NC_SVG_LOAD
    void *doc = rsvg_handle_new_from_data(input, (size_t)bytes, NULL);
    if (!doc) return 0;
    rsvg_handle_set_dpi(doc, 96.0);
    int ok = 0;
    double pw, ph;
    if (!rsvg_handle_get_intrinsic_size_in_pixels(doc, &pw, &ph)) {
        int has_box = 0;
        NcSvgRect box = {0};
        rsvg_handle_get_intrinsic_dimensions(doc, NULL, NULL, NULL, NULL, &has_box, &box);
        pw = has_box ? box.width : 300;
        ph = has_box ? box.height : 150;
    }
    if (!(pw > 0 && ph > 0 && pw <= 32767 && ph <= 32767)) goto finish;
    int w = (int)pw, h = (int)ph;
    w += w < pw;
    h += h < ph;
    if (!within_limits(w, h)) goto finish;
    unsigned *data = new_block(4u*w*h);
    if (!data) goto finish;
    memset(data, 0, 4u*w*h);
    /* CAIRO_FORMAT_ARGB32 uses premultiplied alpha, in native byte order. */
    void *surface = cairo_image_surface_create_for_data((unsigned char *)data, 0, w, h, 4*w);
    void *cr = cairo_create(surface);
    NcSvgRect viewport = {0, 0, w, h};
    if (!cairo_status(cr) && !cairo_surface_status(surface) &&
        rsvg_handle_render_document(doc, cr, &viewport, NULL)) {
        cairo_surface_flush(surface);
        ok = !cairo_status(cr) && !cairo_surface_status(surface);
    }
    cairo_destroy(cr);
    cairo_surface_destroy(surface);
    if (ok) {
        for (int i = 0; i < w*h; ++i) {
            unsigned v = data[i], a = v >> 24;
            if (a == 255) continue;
            data[i] = a << 24;
            if (a) for (int shift = 0; shift <= 16; shift += 8) {
                unsigned c = ((v >> shift & 255)*255 + a/2) / a;
                data[i] |= (c > 255 ? 255 : c) << shift;
            }
        }
        *pixels = data;
        *width = w;
        *height = h;
    } else release_block(data);
finish:
    g_object_unref(doc);
    return ok;
}
#endif

static int nc_svg_decode(const unsigned char *input, int bytes,
                         unsigned **pixels, int *width, int *height) {
    if (!input || bytes < 5 || bytes > NC_IMAGE_BYTES || !pixels || !width || !height) return 0;
    char prefix[48], header[256];
    int w, h, tail = (int)sizeof NC_SVG_END - 1;
    if ((size_t)bytes >= sizeof prefix && !memcmp(input+bytes-tail, NC_SVG_END, tail)) {
        memcpy(prefix, input, sizeof prefix - 1);
        prefix[sizeof prefix - 1] = 0;
        if (sscanf(prefix, "<svg width=\"%5d\" height=\"%5d\"", &w, &h) == 2 &&
            within_limits(w, h)) {
            int start = nc_svg_header(header, sizeof header, w, h);
            if (start && start+tail < bytes && !memcmp(input, header, start))
                return nc_svg_read_png(input+start, bytes-start-tail, w, h, pixels, width, height);
        }
    }
    for (int i = 0; i < bytes; ++i) {
        if (!input[i] || (bytes-i >= 9 && !memcmp(input+i, "<!DOCTYPE", 9)) ||
            (bytes-i >= 8 && !memcmp(input+i, "xml:base", 8))) return 0;
    }
#if defined(__linux__) && !defined(NC_SVG_NO_RENDERER)
    return nc_svg_render(input, bytes, pixels, width, height);
#else
    return -2;
#endif
}
#undef NC_SVG_START
#undef NC_SVG_END
#endif
