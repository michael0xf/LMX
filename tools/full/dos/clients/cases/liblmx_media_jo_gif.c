#include "common.h"
#include "jo_gif.h"

int main(void)
{
    jo_gif_t g = jo_gif_start("test.gif", 16, 16, 0, 7);
    CHECK(g.fp);
    unsigned char img[16 * 16 * 4];
    memset(img, 255, sizeof img);
    jo_gif_frame(&g, img, 1, false);
    jo_gif_end(&g);
    FILE *f = fopen("test.gif", "rb");
    CHECK(f);
    char magic[6];
    CHECK(fread(magic, 1, 6, f) == 6);
    fwrite(magic, 1, 6, stdout);
    CHECK(!fseek(f, -1, SEEK_END));
    printf(" %d", fgetc(f));
    fclose(f);
    return 0;
}
