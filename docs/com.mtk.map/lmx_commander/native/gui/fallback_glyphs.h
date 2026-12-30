#ifndef NC_FALLBACK_GLYPHS_H
#define NC_FALLBACK_GLYPHS_H
#include <stddef.h>

/* A small last resort for UI labels only, after system font matching.
   Single coloured strikes use palette indices; monochrome strikes store
   one bit per pixel, at four sizes hinted by FreeType. */
typedef struct {
    unsigned short offset;
    unsigned char width, height;
} NcFallbackStrike;
typedef struct {
    unsigned utf8;
    NcFallbackStrike strikes[4];
} NcFallbackGlyph;
#include "fallback_data.h"

static const NcFallbackGlyph *nc_fallback_find(const char *text, int bytes) {
    const unsigned char *s = (const unsigned char *)text;
    if (!s || bytes < 2 || bytes > 7 || *s < 0xc2) return NULL;
    /* Keep composite text intact. Only an optional presentation selector
       may follow a single symbol. Keys are the exact UTF-8 bytes. */
    if (bytes > 4 && s[bytes-3] == 0xef && s[bytes-2] == 0xb8 &&
        (s[bytes-1] == 0x8e || s[bytes-1] == 0x8f)) bytes -= 3;
    if (bytes > 4) return NULL;
    unsigned key = 0;
    for (int i = 0; i < bytes; ++i) key = (key << 8) | s[i];
    size_t lo = 0, hi = sizeof nc_fallback_glyphs / sizeof nc_fallback_glyphs[0];
    while (lo < hi) {
        size_t m = lo + (hi - lo) / 2;
        if (key == nc_fallback_glyphs[m].utf8) return nc_fallback_glyphs + m;
        if (key < nc_fallback_glyphs[m].utf8) hi = m;
        else lo = m + 1;
    }
    return NULL;
}

static int nc_fallback_draw(const char *text, int bytes, unsigned *pixels,
                            int pitch, int width, int height, unsigned foreground) {
    const NcFallbackGlyph *g = nc_fallback_find(text, bytes);
    if (!g || !pixels || width < 1 || height < 1 || pitch < width) return 0;
    const NcFallbackStrike *s = g->strikes;
    int colour = !s[1].width;
    int room = height - height / 8;
    if (!colour) {
        for (int i = 1; i < 4; ++i)
            if (g->strikes[i].width <= width && g->strikes[i].height <= room)
                s = g->strikes + i;
    }
    int w = s->width, h = s->height;
    /* Do not resample a native mono strike. Integer zoom on large displays;
       nearest samples for colour emoji and cells smaller than our first size. */
    if (colour || w > width || h > height) {
        if (width * h < room * w) {
            h = (h * width + w / 2) / w;
            w = width;
        } else {
            w = (w * room + h / 2) / h;
            h = room;
        }
        if (!w) w = 1;
        if (!h) h = 1;
    } else if (room >= 48) {
        int zoom = room / 24;
        if (zoom > width / w) zoom = width / w;
        w *= zoom;
        h *= zoom;
    }
    const unsigned char *data = nc_fallback_bits + s->offset;
    pixels += (size_t)((height - h) / 2) * pitch + (width - w) / 2;
    for (int y = 0; y < h; ++y) {
        unsigned *row = pixels + (size_t)y * pitch;
        int line = ((2 * y + 1) * s->height / (2 * h)) * s->width;
        for (int x = 0; x < w; ++x) {
            int pos = line + (2 * x + 1) * s->width / (2 * w);
            if (colour) {
                if (data[pos]) row[x] = nc_fallback_palette[data[pos]];
            } else if (data[pos / 8] & (1u << (pos % 8))) row[x] = foreground;
        }
    }
    return 1;
}
#endif
