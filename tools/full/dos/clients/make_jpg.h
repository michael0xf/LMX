
#include "stb/stb_image_write.h"
static unsigned char jpg[16384];
static size_t size;
static void writer(void *x, void *src, int n)
{
    if (n < 0 || size + n > sizeof jpg)
        exit(2);
    memcpy(jpg + size, src, n);
    size += n;
}
static int encode(void)
{
    unsigned char frame[16 * 16 * 3];
    memset(frame, 64, sizeof frame);
    return stbi_write_jpg_to_func(writer, 0, 16, 16, 3, frame, 90);
}
