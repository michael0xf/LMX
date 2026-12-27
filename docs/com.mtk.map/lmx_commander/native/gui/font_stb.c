/* Single trusted TrueType face, embedded by the builder. stb_truetype
   does not validate untrusted input. Never read a font from a document. */
#define NC_FONT_BUILD
#include "font.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define STBTT_STATIC
#define STB_TRUETYPE_IMPLEMENTATION
#include <stb_truetype.h>

static const unsigned char ttf[] = {
#include <nc_font_ttf.inc>
};

typedef struct {
    stbtt_fontinfo face;
    float scale;
    int baseline;
} Font;

void nc_font_close(void *handle) {
    free(handle);
}

void *nc_font_open(const char *family, int requested_px, int *cell_width, int *cell_height) {
    if (!family || strcmp(family, "monospace") || !cell_width || !cell_height ||
        requested_px < 1 || requested_px > 512) return NULL;
    Font *font = calloc(1, sizeof *font);
    if (!font) return NULL;
    if (!stbtt_InitFont(&font->face, ttf, 0)) goto fail;
    int advance = 0;
    for (const char *s = "AiW.0"; *s; ++s) {
        int glyph = stbtt_FindGlyphIndex(&font->face, *s), width;
        if (!glyph) goto fail;
        stbtt_GetGlyphHMetrics(&font->face, glyph, &width, NULL);
        if (width <= 0 || (advance && width != advance)) goto fail;
        advance = width;
    }
    int ascent, descent, gap;
    stbtt_GetFontVMetrics(&font->face, &ascent, &descent, &gap);
    if (ascent <= descent) goto fail;
    font->scale = stbtt_ScaleForPixelHeight(&font->face, (float)requested_px);
    int width = (int)ceil(advance * font->scale);
    if (width < 1 || width > 512) goto fail;
    *cell_width = (width + 1) & ~1;
    *cell_height = (requested_px + 1) & ~1;
    font->baseline = (int)((*cell_height + (ascent + descent) * font->scale) * 0.5f + 0.5f);
    return font;
fail:
    nc_font_close(font);
    return NULL;
}

/* The caller provides a byte span, not a NUL-terminated string. */
static int scalar(const unsigned char **cursor, const unsigned char *end) {
    int c = *(*cursor)++;
    if (c < 0x80) return c;
    if (c < 0xc2 || c > 0xf4) return -1;
    int n = c < 0xe0 ? 1 : c < 0xf0 ? 2 : 3;
    if (end - *cursor < n) return -1;
    c &= 0x3f >> n;
    for (int i = 0; i < n; ++i) {
        int b = *(*cursor)++;
        if ((b & 0xc0) != 0x80) return -1;
        c = (c << 6) | (b & 0x3f);
    }
    if ((n == 2 && c < 0x800) || (n == 3 && c < 0x10000) ||
        (c >= 0xd800 && c <= 0xdfff) || c > 0x10ffff) return -1;
    return c;
}

static unsigned blend(unsigned bg, unsigned fg, unsigned alpha) {
    unsigned color = 0xff000000u;
    for (int k = 0; k < 24; k += 8) {
        unsigned a = (fg >> k) & 255, b = (bg >> k) & 255;
        color |= ((a * alpha + b * (255 - alpha) + 127) / 255) << k;
    }
    return color;
}

int nc_font_draw(void *handle, const char *utf8, int bytes, unsigned *pixels,
                 int pitch, int width, int height, unsigned foreground) {
    Font *font = handle;
    if (!font || !utf8 || bytes < 1 || bytes > 65535 || !pixels || pitch < width ||
        width < 1 || width > 1024 || height < 1 || height > 512) return 0;
    const unsigned char *s = (const unsigned char *)utf8, *end = s + bytes;
    int base = scalar(&s, end), mark = 0;
    if (base < 0) return 0;
    /* One base and, at most, one centred combining mark. Validate even
       the part of a complex cluster that this port cannot display. */
    while (s < end) {
        int c = scalar(&s, end);
        if (c < 0) return 0;
        if (!mark && c >= 0x300 && c <= 0x36f) mark = c;
    }
    int glyph = stbtt_FindGlyphIndex(&font->face, base);
    if (!glyph) {
        glyph = stbtt_FindGlyphIndex(&font->face, 0xfffd);
        if (!glyph) glyph = stbtt_FindGlyphIndex(&font->face, '?');
        mark = 0;
    }
    for (int layer = 0; layer < 2; ++layer) {
        if (layer) {
            if (!mark) break;
            glyph = stbtt_FindGlyphIndex(&font->face, mark);
            if (!glyph) break;
        }
        int w = 0, h = 0, x0, y0;
        unsigned char *mask = stbtt_GetGlyphBitmap(&font->face, font->scale, font->scale,
                                                    glyph, &w, &h, &x0, &y0);
        if (!mask) {
            if (w && h) return 0;
            continue; /* A blank, e.g. a space. */
        }
        if (layer) x0 = (width - w) / 2;
        else {
            int advance;
            stbtt_GetGlyphHMetrics(&font->face, glyph, &advance, NULL);
            x0 += (int)floor((width - advance * font->scale) * 0.5f + 0.5f);
        }
        y0 += font->baseline;
        for (int y = y0 < 0 ? -y0 : 0; y < h && y0 + y < height; ++y) {
            unsigned *dst = pixels + (size_t)(y0 + y) * pitch;
            for (int x = x0 < 0 ? -x0 : 0; x < w && x0 + x < width; ++x)
                dst[x0+x] = blend(dst[x0+x], foreground, mask[(size_t)y * w + x]);
        }
        stbtt_FreeBitmap(mask, NULL);
    }
    return 1;
}
