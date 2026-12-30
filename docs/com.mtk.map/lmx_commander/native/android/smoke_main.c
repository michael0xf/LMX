/* First Android window: the same SDL port, font and touch path as Commander.
   A later APK will load the translated Commander graph instead of this frame. */
#include "../port_frame.h"
#include "../gui/port_sdl.h"
#include "../gui/font.h"
#include <stdio.h>

static void nc_put(int x, int y, const char *s, unsigned role) {
    NcFrame *f = &nc_frame;
    if (f->failed || y < 0 || y >= f->rows) return;
    while (*s && x < f->cols) {
        unsigned char c = (unsigned char)*s;
        int n = c < 0x80 ? 1 : c < 0xe0 ? 2 : c < 0xf0 ? 3 : 4;
        if (f->used + (size_t)n >= f->room) {
            size_t room = f->room ? f->room * 2 : 256;
            char *text = realloc(f->text, room);
            if (!text) return;
            f->text = text;
            f->room = room;
        }
        NcCell *cell = f->cells + y * f->cols + x;
        cell->off = (unsigned)f->used;
        cell->len = (unsigned short)n;
        cell->width = 1;
        cell->role = (unsigned char)role;
        cell->start = 1;
        memcpy(f->text + f->used, s, (size_t)n);
        f->used += (size_t)n;
        s += n;
        ++x;
    }
}

int SDL_main(int argc, char **argv) {
    (void)argc;
    (void)argv;
    if (!nc_gui_open(20)) return 1;
    int px = 0, py = 0, cols = 0, rows = 0;
    int face_w = 0, face_h = 0;
    void *face = nc_font_open("monospace", nc_gui_pixels(20), &face_w, &face_h);
    if (!face || !nc_gui_use_font(face, face_w, face_h) ||
        !nc_gui_geometry(&cols, &rows, &px, &py)) {
        nc_gui_close();
        return 1;
    }
    char keys[8] = {0};
    int last = 0, mx = 0, my = 0;
    for (;;) {
        nc_gui_geometry(&cols, &rows, &px, &py);
        nc_frame_begin(cols, rows, 0);
        nc_put(0, 0, "LMX Commander  Android", 40);
        nc_put(0, 2, "Touch = mouse: tap, drag, two-finger scroll", 40);
        char line[80];
        snprintf(line, sizeof line, "event %d  cell %d,%d  grid %dx%d", last, mx, my, cols, rows);
        nc_put(0, 4, line, 40);
        nc_frame_finish(my, mx);
        int x = mx, y = my;
        int k = nc_gui_event(50, keys, &x, &y);
        if (k == 1521) break;
        if (k) {
            last = k;
            mx = x;
            my = y;
        }
    }
    nc_gui_close();
    nc_frame_close();
    return 0;
}
