#include "common.h"
#include "cute_headers/cute_png.h"

int main(void)
{
    cp_image_t img = cp_load_blank(3, 2);
    CHECK(img.pix);
    printf("%d %d", img.w, img.h);
    cp_free_png(&img);
    return 0;
}
