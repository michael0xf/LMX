#include "common.h"
extern void jo_write_mpeg(FILE *, const unsigned char *, int, int, int);

int main(void)
{
    unsigned char img[32 * 32 * 4] = {0};
    FILE *f = fopen("test.mpg", "wb");
    CHECK(f);
    jo_write_mpeg(f, img, 32, 32, 25);
    CHECK(!fclose(f));
    f = fopen("test.mpg", "rb");
    CHECK(f);
    unsigned header = ~0u;
    int ch;
    while ((ch = fgetc(f)) != EOF) {
        header = (header << 8) | ch;
        if (header == 0x1b3)
            break;
    }
    printf("%08x", header);
    fclose(f);
    return 0;
}
