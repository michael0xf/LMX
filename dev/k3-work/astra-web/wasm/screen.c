// The same WASM module clips all text to terminal cells and rasterizes
// graphics. Only the verified, built-in font ever reaches stb_truetype.
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <wchar.h>
#define STBTT_STATIC
#define STB_TRUETYPE_IMPLEMENTATION
#include "stb/stb_truetype.h"
#include "utf8/utf8.h"
#include "mono.h"

#define EXPORT(name) __attribute__((export_name(#name)))
enum { CW = 10, CH = 22, WIDE = CW * 2 };
static utf8_int8_t text[16384];
static stbtt_fontinfo font;
static uint32_t *pixels;
static int stride, height;
static const uint32_t colors[] = { 0x071a69, 0xcdd8ef, 0x64e9ed };
struct glyph { int code; unsigned char mask[CH][WIDE]; };
static struct glyph cache[512];

EXPORT(screen_text) void *screen_text(void) { return text; }
EXPORT(screen_capacity) int screen_capacity(void) { return sizeof(text); }
EXPORT(cell_width) int cell_width(void) { return CW; }
EXPORT(cell_height) int cell_height(void) { return CH; }

EXPORT(screen_begin) uint32_t *screen_begin(int cols, int lines) {
    if (cols < 1 || cols > 820 || lines < 1 || lines > 203) return NULL;
    if (!pixels && !stbtt_InitFont(&font, mono, 0)) return NULL;
    if (stride != cols * CW || height != lines * CH) {
        uint32_t *next = realloc(pixels, (size_t)cols * CW * lines * CH * sizeof(*pixels));
        if (!next) return NULL;
        pixels = next;
        stride = cols * CW;
        height = lines * CH;
    }
    return pixels;
}

static void paint(int code, int x, int y, int cells, uint32_t ink) {
    struct glyph *g = cache + (code % 512);
    if (g->code != code) {
        int x0, y0, x1, y1;
        const float scale = stbtt_ScaleForMappingEmToPixels(&font, 16);
        int id = stbtt_FindGlyphIndex(&font, code);
        stbtt_GetGlyphBitmapBox(&font, id, scale, scale, &x0, &y0, &x1, &y1);
        int w = x1 - x0, h = y1 - y0, top = 16 + y0;
        int left = (cells * CW - w) / 2;
        memset(g->mask, 0, sizeof(g->mask));
        if (w > 0 && h > 0 && left >= 0 && top >= 0 && left + w <= WIDE && top + h <= CH)
            stbtt_MakeGlyphBitmap(&font, &g->mask[top][left], w, h, WIDE, scale, scale, id);
        g->code = code;
    }
    for (int j = 0; j < CH; j++) {
        uint32_t *dest = pixels + (y + j) * stride + x;
        for (int i = 0; i < cells * CW; i++) {
            unsigned a = g->mask[j][i];
            if (!a) continue;
            unsigned b = 256 - a;
            dest[i] = ((((ink & 0xff00ff) * a + (dest[i] & 0xff00ff) * b) >> 8) & 0xff00ff)
                    | ((((ink & 0x00ff00) * a + (dest[i] & 0x00ff00) * b) >> 8) & 0x00ff00);
        }
    }
}

// The host supplies complete UTF-8 sequences via TextEncoder.encodeInto.
// Return both byte count and occupied columns for ANSI terminal padding.
EXPORT(screen_cell) unsigned screen_cell(int col, int row, int span, int style) {
    int x = col * CW, y = row * CH;
    if (pixels) {
        if (col < 0 || row < 0 || span < 1 || span > stride / CW || col > stride / CW - span ||
            row >= height / CH || (unsigned)style > 2) return 0;
        for (int j = 0; j < CH; j++) {
            uint32_t *dest = pixels + stride * (y + j) + x;
            for (int i = 0; i < span * CW; i++) dest[i] = colors[style];
        }
    }
    const utf8_int8_t *p = text;
    int used = 0, previous = 0;
    while (*p) {
        utf8_int32_t cp;
        const utf8_int8_t *next = utf8codepoint(p, &cp);
        int n = wcwidth(cp);
        if (n < 0 || n > 2) n = 1;
        if (used + n > span) break;
        if (pixels && cp != ' ' && (n || previous))
            paint(cp, x + (n ? used : used - previous) * CW, y, n ? n : previous,
                  style ? colors[0] : 0xf6f7ff);
        if (n) previous = n;
        used += n;
        p = next;
    }
    return ((unsigned)used << 16) | (unsigned)(p - text);
}
