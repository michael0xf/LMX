#include "common.h"
#include "libnsbmp/include/libnsbmp.h"
static unsigned char image[] = {66, 77, 58, 0, 0, 0, 0, 0, 0,  0, 54, 0, 0, 0, 40, 0, 0, 0, 1, 0,
                                0,  0,  1,  0, 0, 0, 1, 0, 24, 0, 0,  0, 0, 0, 4,  0, 0, 0, 0, 0,
                                0,  0,  0,  0, 0, 0, 0, 0, 0,  0, 0,  0, 0, 0, 3,  2, 1, 0};
static unsigned char pixel[4];
static void destroy(void *p) {}
static unsigned char *get(void *p) { return p; }
static void *create(int w, int h, unsigned s) { return (w == 1 && h == 1) ? pixel : NULL; }

int main(void)
{
    bmp_bitmap_callback_vt cb = {create, destroy, get};
    bmp_image img;
    CHECK(!bmp_create(&img, &cb));
    CHECK(!bmp_analyse(&img, sizeof image, image));
    CHECK(!bmp_decode(&img));
    hex(pixel, 3);
    bmp_finalise(&img);
    return 0;
}
