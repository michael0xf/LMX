/* Symbols the desktop Commander supplies from L2 tables, SSH and nc_image.
   The first Android window uses the same GUI port without those panes. */
#include "../gui/image.h"

int nc_table_active;
int nc_panel_zoom;

int nc_table_clipboard(const char *text) {
    (void)text;
    return 0;
}

int nc_ssh_clipboard(const char *text) {
    (void)text;
    return 0;
}

int nc_image_decode(const unsigned char *input, int bytes,
                    unsigned int **pixels, int *width, int *height) {
    (void)input; (void)bytes; (void)pixels; (void)width; (void)height;
    return 0;
}

int nc_image_decode_page(const unsigned char *input, int bytes,
                         int page, int *pages, unsigned **pixels, int *width, int *height) {
    (void)input; (void)bytes; (void)page; (void)pages; (void)pixels; (void)width; (void)height;
    return 0;
}

int nc_image_decode_source(const unsigned char *input, int bytes,
                           int page, int *pages, unsigned **pixels, int *width, int *height,
                           NcImageJpeg *jpeg) {
    (void)input; (void)bytes; (void)page; (void)pages; (void)pixels; (void)width; (void)height; (void)jpeg;
    return 0;
}

int nc_image_encode_source(const char *suffix, const unsigned *pixels,
                           int w, int h, const NcImageJpeg *jpeg, unsigned char **out) {
    (void)suffix; (void)pixels; (void)w; (void)h; (void)jpeg; (void)out;
    return 0;
}

int nc_image_encode(const char *suffix, const unsigned *pixels,
                    int width, int height, unsigned char **out) {
    (void)suffix; (void)pixels; (void)width; (void)height; (void)out;
    return 0;
}

void nc_image_release(unsigned char *out) {
    (void)out;
}

void nc_image_free(unsigned int *pixels) {
    (void)pixels;
}

int nc_gif_read(const unsigned char *data, int bytes, int *w, int *h,
                unsigned ***frames, int **delays) {
    (void)data; (void)bytes; (void)w; (void)h; (void)frames; (void)delays;
    return 0;
}

int nc_gif_write(unsigned **frames, const int *delays, int count,
                 int w, int h, unsigned char **out) {
    (void)frames; (void)delays; (void)count; (void)w; (void)h; (void)out;
    return 0;
}
