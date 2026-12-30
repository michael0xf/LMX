/* A C client of the same shared object as Commander. No window or SDL needed. */
#include "font.h"
#include <stdio.h>
#include <stdlib.h>

#define CHECK(test) do { if (!(test)) { \
    fprintf(stderr, "font check failed on line %d: %s\n", __LINE__, #test); \
    exit(1); \
} } while (0)

static void sample(void *font, const char *text, int bytes, int width, int height) {
    int pitch = width + 7;
    unsigned bg = 0xff123456u;
    unsigned *all = malloc((size_t)(height + 2) * pitch * sizeof *all);
    CHECK(all);
    for (int i = 0; i < pitch * (height + 2); ++i) all[i] = bg;
    unsigned *cell = all + pitch + 3;
    CHECK(nc_font_draw(font, text, bytes, cell, pitch, width, height, 0xffffffffu) == 1);
    int ink = 0;
    for (int y = 0; y < height + 2; ++y) {
        for (int x = 0; x < pitch; ++x) {
            unsigned color = all[y * pitch + x];
            if (x < 3 || x >= 3 + width || y == 0 || y > height) CHECK(color == bg);
            else if (color != bg) {
                CHECK((color >> 24) == 255);
                ++ink;
            }
        }
    }
    CHECK(ink > 0 && ink < width * height);
    free(all);
}

int main(void) {
    int w = 0, h = 0;
    CHECK(!nc_font_open("LMX Missing Test Family 734951", 20, &w, &h));
    void *f = nc_font_open("monospace", 20, &w, &h);
    CHECK(f && w > 0 && h > 0 && w <= 512 && h <= 512);
    const char latin[] = {'W'};
    sample(f, latin, 1, w, h);
    sample(f, "\xd0\x96", 2, w, h);          /* Cyrillic Zhe */
    sample(f, "e\xcc\x81", 3, w, h);         /* combining accent */
    sample(f, "\xe6\xbc\xa2", 3, 2 * w, h); /* CJK or a missing-glyph box */
    unsigned *pixels = calloc((size_t)w * h, sizeof *pixels);
    CHECK(pixels);
    CHECK(!nc_font_draw(f, "\x80", 1, pixels, w, w, h, 0xffffffffu));
    CHECK(!nc_font_draw(f, "x", 1, pixels, w - 1, w, h, 0xffffffffu));
    free(pixels);
    nc_font_close(f);
    int bigger_w=0,bigger_h=0;
    f=nc_font_open("monospace",32,&bigger_w,&bigger_h);
    CHECK(f && bigger_w>=w && bigger_h>h);
    sample(f, "\\", 1, bigger_w, bigger_h);
    nc_font_close(f);
    printf("PASS ncfont: %dx%d to %dx%d, clusters, padding and invalid input\n", w, h, bigger_w, bigger_h);
    return 0;
}
