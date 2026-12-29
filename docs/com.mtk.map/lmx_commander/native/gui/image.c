/* Both front ends share the checked raster reader and the PDF/TIFF ports.
   The terminal links these directly, without a window runtime. */
#ifndef NC_IMAGE_TERMINAL
#define NC_IMAGE_BUILD
#endif
#include "image.h"
#include <limits.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <miniz.h>
#ifndef NC_IMAGE_TERMINAL
#include <src/webp/decode.h>
#include <src/webp/demux.h>
#endif

#if UINT_MAX != 0xffffffffU || CHAR_BIT != 8
#error Commander requires 32-bit unsigned int and 8-bit bytes
#endif

/* Charge stb and WebP for live storage including the output raster.
   Each allocation has an aligned length prefix. On success ownership of
   the last block passes to the viewer, independently of the next job. */
#ifndef NC_IMAGE_WORK
#define NC_IMAGE_WORK (320u * 1024 * 1024)
#endif
typedef union { size_t total; long double alignment; } Block;
#if defined(__TINYC__) && defined(NC_IMAGE_TERMINAL)
/* TinyCC has no TLS. Only the terminal UI owner calls this codec. */
static size_t used;
#else
static __thread size_t used;
#endif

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

#ifndef NC_IMAGE_TERMINAL
/* Compile libwebp's allocation module once, here, with the same budget
   as stb. Its checked WebPSafeMalloc/Calloc/Free remain in effect. */
#define malloc new_block
#define calloc zero_block
#define free release_block
#include <src/utils/utils.c>
#undef free
#undef calloc
#undef malloc
#endif

#define STBI_MALLOC new_block
#define STBI_REALLOC resize_block
#define STBI_FREE release_block
#define STBI_ONLY_JPEG
#define STBI_ONLY_GIF
#define STBI_ONLY_BMP
#define STBI_ONLY_PNG
#define STBI_ONLY_PSD
#define STBI_ONLY_TGA
#define STBI_ONLY_HDR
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

#ifndef NC_IMAGE_TERMINAL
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

#endif

static unsigned char *first_image(const unsigned char *p, int bytes, int *w, int *h) {
#ifndef NC_IMAGE_TERMINAL
    if (!memcmp(p, "RIFF", 4) && !memcmp(p + 8, "WEBP", 4))
        return first_webp(p, (size_t)bytes, w, h);
#endif
    stbi_info_res info = stbi_info2_from_memory(p, bytes);
    const int top_down = info.type == STBI_type_bmp && info.y < 0 && info.y != INT_MIN;
    unsigned char *normalized = NULL;
    if (top_down) info.y = -info.y;
    if (!within_limits(info.x, info.y)) return NULL;
    switch (info.type) {
    case STBI_type_tga:
    case STBI_type_psd:
    case STBI_type_hdr:
        break;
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

#include "image_raster.h"
#include "image_tiff.h"
#include "image_pdfio.h"
#ifndef NC_IMAGE_TERMINAL
#include "image_pdf_bitmap.h"
#include "image_pdf_scan.h"
#include "image_pdf.h"
#endif

static int nc_png_encode(const unsigned *pixels, int w, int h, unsigned char **out) {
    unsigned char *rgba = nc_raster_rgba(pixels, w*h, 0);
    if (!rgba) return 0;
    size_t n = 0;
    unsigned char *data = tdefl_write_image_to_png_file_in_memory(rgba,w,h,4,&n);
    free(rgba);
    if (!data || !n || n > NC_IMAGE_BYTES) { free(data); return 0; }
    *out = data;
    return (int)n;
}

#include "image_ico.h"
#ifndef NC_IMAGE_TERMINAL
#include "image_svg.h"
#endif

int nc_image_encode(const char *ext, const unsigned *pixels, int w, int h, unsigned char **out) {
    if (!out) return 0;
    *out = NULL;
    if (!ext || !pixels || !within_limits(w,h)) return 0;
    if (!strcmp(ext,".png")) return nc_png_encode(pixels,w,h,out);
    if (!strcmp(ext,".ico")) return nc_ico_encode(pixels,w,h,out);
#ifdef NC_IMAGE_TERMINAL
    return 0;
#else
    if (!strcmp(ext,".pdf")) return nc_pdf_encode(pixels,w,h,out);
    if (!strcmp(ext,".svg")) return nc_svg_encode(pixels,w,h,out);
    if (!strcmp(ext,".tiff") || !strcmp(ext,".tif")) return nc_tiff_encode(pixels,w,h,out);
    return nc_raster_encode(ext,pixels,w,h,out);
#endif
}

void nc_image_release(unsigned char *out) { free(out); }

#ifndef NC_IMAGE_TERMINAL
static int looks_like_svg(const unsigned char *p, int n) {
    int i = n >= 3 && !memcmp(p,"\xef\xbb\xbf",3) ? 3 : 0;
    if (n > 4096) n = 4096;
    while (i < n && (p[i]==' ' || p[i]=='\t' || p[i]=='\n' || p[i]=='\r')) ++i;
    if (i == n || p[i] != '<') return 0;
    for (; i+4 <= n; ++i) if (!memcmp(p+i,"<svg",4)) return 1;
    return 0;
}
#endif

int nc_image_decode_source(const unsigned char *input,int bytes,int page,int *pages,
                           unsigned **pixels,int *width,int *height,NcImageJpeg *jpeg) {
    if (jpeg) *jpeg=(NcImageJpeg){0};
    if (pixels) *pixels = NULL;
    if (width) *width = 0;
    if (height) *height = 0;
    if (pages) *pages = 0;
    if (!pixels || !width || !height || !pages || !input ||
        bytes < 5 || bytes > NC_IMAGE_BYTES || page < 0) return 0;
    int w=0, h=0, count=1, ok=1;
    unsigned *out=NULL;
#ifndef NC_IMAGE_TERMINAL
    if (!memcmp(input,"%PDF-",5))
        ok=nc_pdf_decode(input,bytes,page,&count,&out,&w,&h,jpeg);
    else
#endif
    if (!memcmp(input,"II*\0",4) || !memcmp(input,"MM\0*",4) ||
             !memcmp(input,"II+\0",4) || !memcmp(input,"MM\0+",4))
        ok=nc_tiff_decode(input,bytes,page,&count,&out,&w,&h);
    else if (page) return 0;
    else if (!memcmp(input,"qoif",4) || (input[0]=='P' && input[1]>='1' && input[1]<='7'))
        ok=nc_raster_decode(input,bytes,&out,&w,&h);
#ifndef NC_IMAGE_TERMINAL
    else if (looks_like_svg(input,bytes)) {
        ok=nc_svg_decode(input,bytes,&out,&w,&h,jpeg);
    }
#endif
    else {
        if (bytes < 12) return 0;
        unsigned char *rgba = !memcmp(input,"\0\0\1\0",4)
            ? nc_ico_read(input,bytes,&w,&h) : first_image(input,bytes,&w,&h);
        if (!rgba) return 0;
        if (jpeg && input[0]==0xff && input[1]==0xd8) {
            jpeg->data=malloc(bytes);
            if (!jpeg->data) { release_block(rgba); return 0; }
            memcpy(jpeg->data,input,bytes);
            jpeg->size=bytes;
        }
        out = (unsigned *)rgba;
        for (int i=0; i<w*h; ++i) {
            const unsigned char *p=rgba+4*i;
            out[i]=p[2] | p[1]<<8 | p[0]<<16 | (unsigned)p[3]<<24;
        }
    }
    if (ok!=1 || !out || !within_limits(w,h) || page>=count) {
        if (ok==-1 && count>1) *pages=count;
        if (jpeg) { free(jpeg->data); *jpeg=(NcImageJpeg){0}; }
        release_block(out);
        return ok<0 ? ok : 0;
    }
    used -= ((Block *)out - 1)->total;
    *pixels=out;
    *width=w;
    *height=h;
    *pages=count;
    return 1;
}

int nc_image_decode_page(const unsigned char *input,int bytes,int page,int *pages,
                         unsigned **pixels,int *width,int *height) {
    return nc_image_decode_source(input,bytes,page,pages,pixels,width,height,NULL);
}

int nc_image_encode_source(const char *ext,const unsigned *pixels,int w,int h,
                           const NcImageJpeg *jpeg,unsigned char **out) {
    if (!out) return 0;
    *out=NULL;
    if (!pixels || !within_limits(w,h) || !ext) return 0;
    if (jpeg && jpeg->data && jpeg->size>0 && jpeg->size<=NC_IMAGE_BYTES) {
        if (!strcmp(ext,".jpg") || !strcmp(ext,".jpeg") || !strcmp(ext,".jpe")) {
            *out=malloc(jpeg->size);
            if (!*out) return 0;
            memcpy(*out,jpeg->data,jpeg->size);
            return jpeg->size;
        }
#ifndef NC_IMAGE_TERMINAL
        if (!strcmp(ext,".svg")) return nc_svg_wrap(jpeg->data,jpeg->size,w,h,"jpeg",out);
        if (!strcmp(ext,".pdf")) {
            int components=nc_pdf_jpeg_components(jpeg,w,h);
            if (components==1 || components==3)
                return nc_pdf_wrap(jpeg,w,h,components,out);
        }
#endif
    }
    return nc_image_encode(ext,pixels,w,h,out);
}

int nc_image_decode(const unsigned char *input, int bytes,
                    unsigned int **pixels, int *width, int *height) {
    int pages;
    return nc_image_decode_page(input,bytes,0,&pages,pixels,width,height)==1;
}

void nc_image_free(unsigned int *pixels) {
    if (pixels) free((Block *)pixels - 1);
}

#include "../pdf/port_pdf_codec.h"
#ifndef NC_IMAGE_TERMINAL
#include "image_gif.h"
#endif
