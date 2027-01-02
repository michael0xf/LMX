#include "common.h"
#include "ports/fatfs.c"

int main(void)
{
    size_t size = 8 * 1024 * 1024;
    unsigned char *bytes = malloc(size);
    CHECK(bytes);
    for (int fmt = 1; fmt <= 2; fmt++) {
        memset(bytes, 0, size);
        CHECK(!lmx_fat_attach(bytes, size, fmt));
        FIL f;
        UINT n;
        CHECK(!f_open(&f, "0:/Пример.txt", 0x0a));
        CHECK(!f_write(&f, "LMX WASI\n", 9, &n) && n == 9);
        CHECK(!f_close(&f));
        CHECK(!lmx_fat_detach());
        CHECK(!lmx_fat_attach(bytes, size, 0));
        char s[9];
        CHECK(!f_open(&f, "0:/Пример.txt", 1));
        CHECK(!f_read(&f, s, 9, &n) && n == 9);
        CHECK(!f_close(&f));
        CHECK(!lmx_fat_detach());
        CHECK(s[8] == '\n');
        if (fmt == 2)
            putchar(' ');
        fwrite(s, 1, 8, stdout);
    }
    free(bytes);
    return 0;
}
