#ifndef NC_IMAGE_SVG_H
#define NC_IMAGE_SVG_H

#include <stdio.h>
#include <yxml.h>

/* Paint stores a raster in SVG as one PNG or unmodified JPEG. */
#define NC_SVG_START "<svg width=\"%d\" height=\"%d\" "
#define NC_SVG_END "\"/>\n</svg>\n"

static int nc_svg_header(char *header, size_t cap, int w, int h, const char *type) {
    int n = snprintf(header, cap, NC_SVG_START
        "viewBox=\"0 0 %d %d\" xmlns=\"http://www.w3.org/2000/svg\" "
        "xmlns:xlink=\"http://www.w3.org/1999/xlink\">\n"
        "<image width=\"%d\" height=\"%d\" xlink:href=\"data:image/%s;base64,",
        w, h, w, h, w, h, type);
    return n > 0 && (size_t)n < cap ? n : 0;
}

static int nc_svg_wrap(const unsigned char *data, int n, int w, int h, const char *type, unsigned char **out) {
    static const char alphabet[] =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    if (!out) return 0;
    *out = NULL;
    if (!data || n<=0 || n>NC_IMAGE_BYTES || !within_limits(w, h)) return 0;
    char header[256];
    int start = nc_svg_header(header, sizeof header, w, h, type);
    if (!start) return 0;
    size_t bytes = start + 4u*((n+2)/3) + sizeof NC_SVG_END - 1;
    unsigned char *file = bytes <= NC_IMAGE_BYTES ? malloc(bytes) : NULL;
    if (!file) return 0;
    memcpy(file, header, start);
    unsigned char *p = file + start;
    for (int i = 0; i < n; i += 3) {
        unsigned v = (unsigned)data[i] << 16;
        if (i+1 < n) v |= data[i+1] << 8;
        if (i+2 < n) v |= data[i+2];
        *p++ = alphabet[v >> 18];
        *p++ = alphabet[v >> 12 & 63];
        *p++ = i+1 < n ? alphabet[v >> 6 & 63] : '=';
        *p++ = i+2 < n ? alphabet[v & 63] : '=';
    }
    memcpy(p, NC_SVG_END, sizeof NC_SVG_END - 1);
    *out = file;
    return (int)bytes;
}

static int nc_svg_encode(const unsigned *pixels,int w,int h,unsigned char **out) {
    unsigned char *png=NULL;
    int n=nc_png_encode(pixels,w,h,&png);
    int result=nc_svg_wrap(png,n,w,h,"png",out);
    free(png);
    return result;
}

/* Decode a single raster data URI in place. Prefixes are checked twice:
   once for a supported media type, once for its byte signature. In particular,
   no nested SVG or PDF can invoke a second document renderer. */
static int nc_svg_unpack(unsigned char *uri, int size) {
    char header[128];
    int len=0, pos=0;
    while (pos<size && uri[pos]!=',') {
        int c=uri[pos++];
        if (c==' ' || c=='\r' || c=='\n' || c=='\t') continue;
        if (!c || len+1>=(int)sizeof header) return 0;
        header[len++]=(char)(c>='A' && c<='Z' ? c+('a'-'A') : c);
    }
    header[len]=0;
    if (pos==size || len<19 || strncmp(header,"data:image/",11) ||
        strcmp(header+len-7,";base64")) return 0;
    char *type=header+11;
    *strchr(type,';')=0;
    int jpeg=!strcmp(type,"jpeg") || !strcmp(type,"jpg") || !strcmp(type,"pjpeg");
    int n=0, bits=0, pad=0;
    unsigned v=0;
    for (++pos;pos<size;++pos) {
        int c=uri[pos];
        if (c==' ' || c=='\r' || c=='\n' || c=='\t') continue;
        if (c=='=') { if (++pad>2) return 0; continue; }
        if (pad) return 0;
        if (c>='A' && c<='Z') c-='A';
        else if (c>='a' && c<='z') c=c-'a'+26;
        else if (c>='0' && c<='9') c=c-'0'+52;
        else if (c=='+') c=62;
        else if (c=='/') c=63;
        else return 0;
        v=(v<<6)|(unsigned)c;
        bits+=6;
        if (bits>=8) { bits-=8; uri[n++]=(unsigned char)(v>>bits); }
    }
    if (n<12 || bits>4 || (pad && bits!=2*pad) || (v&((1u<<bits)-1))) return 0;
    if (jpeg && !memcmp(uri,"\xff\xd8\xff",3) && uri[n-2]==255 && uri[n-1]==217) return n;
    if (!strcmp(type,"png") && !memcmp(uri,"\211PNG\r\n\032\n",8)) return n;
    if (!strcmp(type,"webp") && !memcmp(uri,"RIFF",4) && !memcmp(uri+8,"WEBP",4)) return n;
    if (!strcmp(type,"gif") && (!memcmp(uri,"GIF87a",6) || !memcmp(uri,"GIF89a",6))) return n;
    if (!strcmp(type,"bmp") && !memcmp(uri,"BM",2)) return n;
    return 0;
}

/* A single embedded image is a raster container. Extract its original pixels,
   independent of the display size or viewBox. For any composition leave the
   entire page to the optional renderer, never return just its first image.
   Positive result: malloc-owned data. Zero: invalid. Negative: needs layout. */
static int nc_svg_payload(const unsigned char *input, int bytes, unsigned char **out) {
    *out=NULL;
    if (!input || bytes<5 || bytes>NC_IMAGE_BYTES) return 0;
    for (int i=0;i<bytes;++i) {
        if (!input[i] || (bytes-i>=9 && !memcmp(input+i,"<!DOCTYPE",9)) ||
            (bytes-i>=8 && !memcmp(input+i,"xml:base",8))) return 0;
    }
    yxml_t xml;
    unsigned char stack[4096], *uri=NULL;
    int depth=0, skip=0, images=0, attr=0, n=0, status=0;
    yxml_init(&xml,stack,sizeof stack);
    for (int i=0;i<bytes;++i) {
        yxml_ret_t event=yxml_parse(&xml,input[i]);
        if (event<0) goto finish;
        if (event==YXML_ELEMSTART) {
            const char *name=xml.elem;
            ++depth;
            if (skip) continue;
            if (depth==1) {
                if (strcmp(name,"svg")) goto finish;
            } else if (!strcmp(name,"metadata") || !strcmp(name,"title") ||
                       !strcmp(name,"desc") || !strcmp(name,"defs")) skip=depth;
            else if (!strcmp(name,"image")) {
                if (++images>1) { status=-1; goto finish; }
            } else if (strcmp(name,"g")) { status=-1; goto finish; }
        } else if (event==YXML_ELEMEND) {
            if (skip==depth) skip=0;
            --depth;
        } else if (!skip && event==YXML_ATTRSTART) {
            const char *a=xml.attr;
            if (!strcmp(a,"mask") || !strcmp(a,"filter") || !strcmp(a,"clip-path") ||
                !strcmp(a,"opacity") || !strcmp(a,"style") || !strcmp(a,"display") ||
                !strcmp(a,"visibility") || !strcmp(a,"transform")) {
                status=-1;
                goto finish;
            }
            if (!strcmp(xml.elem,"image") && (!strcmp(a,"href") || !strcmp(a,"xlink:href"))) {
                if (uri) { status=-1; goto finish; }
                uri=malloc((size_t)bytes);
                if (!uri) goto finish;
                attr=1;
            }
        } else if (attr && event==YXML_ATTRVAL) {
            /* yxml expands character references and normalises whitespace. */
            for (int j=0;xml.data[j];++j) {
                if (n>=bytes) goto finish;
                uri[n++]=(unsigned char)xml.data[j];
            }
        } else if (event==YXML_ATTREND) attr=0;
    }
    if (depth || yxml_eof(&xml)!=YXML_OK) goto finish;
    if (!images) { status=-1; goto finish; }
    if (uri) status=nc_svg_unpack(uri,n);
finish:
    if (status>0) *out=uri;
    else free(uri);
    return status;
}

#if defined(NC_SYSTEM_RENDERERS) && defined(__linux__) && !defined(NC_SVG_NO_RENDERER)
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
                         unsigned **pixels, int *width, int *height, NcImageJpeg *jpeg) {
    if (!pixels || !width || !height) return 0;
    unsigned char *data=NULL;
    int n=nc_svg_payload(input,bytes,&data);
    if (n>=0) {
        int ok=n && nc_image_decode(data,n,pixels,width,height);
        if (ok && jpeg && data[0]==255 && data[1]==216) {
            jpeg->data=data;
            jpeg->size=n;
        } else free(data);
        /* nc_image_decode detached the raster. Reattach until our own
           caller transfers ownership of this same block to Paint. */
        if (ok) used+=((Block *)*pixels-1)->total;
        return ok;
    }
#if defined(NC_SYSTEM_RENDERERS) && defined(__linux__) && !defined(NC_SVG_NO_RENDERER)
    return nc_svg_render(input, bytes, pixels, width, height);
#else
    return -2;
#endif
}
#undef NC_SVG_START
#undef NC_SVG_END
#endif
