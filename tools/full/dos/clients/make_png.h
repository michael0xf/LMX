
#include "lodepng/lodepng.h"
static unsigned char *image;
static size_t length;
static int encode(void)
{
    unsigned char pixel[] = {32, 64, 128, 255};
    return lodepng_encode32(&image, &length, pixel, 1, 1);
}
