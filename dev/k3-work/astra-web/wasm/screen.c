// The same WASM module clips all text to terminal cells and rasterizes
// graphics through the same ncfont implementation as native Commander.
#include <stdlib.h>
#include <stdint.h>
#include <wchar.h>
#include "font.h"
#include "utf8/utf8.h"

#define EXPORT(name) __attribute__((export_name(#name)))
enum { CW = 10, CH = 22, FONT_HEIGHT = 18 };
static utf8_int8_t text[16384];
static void *font;
static uint32_t *pixels;
static int stride, height;
static const uint32_t colors[] = { 0x071a69, 0xcdd8ef, 0x64e9ed };
EXPORT(screen_text) void *screen_text(void) { return text; }
EXPORT(screen_capacity) int screen_capacity(void) { return sizeof(text); }
EXPORT(cell_width) int cell_width(void) { return CW; }
EXPORT(cell_height) int cell_height(void) { return CH; }

EXPORT(screen_begin) uint32_t *screen_begin(int cols, int lines) {
    if (cols < 1 || cols > 820 || lines < 1 || lines > 203) return NULL;
    if (!font) {
        int width, height_px;
        font = nc_font_open("monospace", FONT_HEIGHT, &width, &height_px);
        if (!font) return NULL;
    }
    if (stride != cols * CW || height != lines * CH) {
        uint32_t *next = realloc(pixels, (size_t)cols * CW * lines * CH * sizeof(*pixels));
        if (!next) return NULL;
        pixels = next;
        stride = cols * CW;
        height = lines * CH;
    }
    return pixels;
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
    int used = 0;
    while (*p) {
        utf8_int32_t cp;
        const utf8_int8_t *next = utf8codepoint(p, &cp);
        int n = wcwidth(cp);
        if (n < 0 || n > 2) n = 1;
        if (used + n > span) break;
        // Pass a base character and its combining marks as one cluster.
        while (*next) {
            utf8_int32_t mark;
            const utf8_int8_t *after = utf8codepoint(next, &mark);
            if (wcwidth(mark) != 0) break;
            next = after;
        }
        if (pixels && n && cp != ' ') {
            int top = y + (CH - FONT_HEIGHT) / 2;
            nc_font_draw(font, (const char *)p, next - p,
                         pixels + top * stride + x + used * CW,
                         stride, n * CW, FONT_HEIGHT, style ? colors[0] : 0xf6f7ff);
        }
        used += n;
        p = next;
    }
    return ((unsigned)used << 16) | (unsigned)(p - text);
}
