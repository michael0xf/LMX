#include "common.h"
#include "extensions/storage_extra/config/ffconf.h"
#include "fatfs/source/ff.h"

int main(void)
{
    FATFS fs;
    FIL f;
    MKFS_PARM opt = {0};
    unsigned char work[4096];
    UINT n;
    const char *name = "0:/LMX roundtrip.txt";
    opt.fmt = FM_FAT | FM_SFD;
    CHECK(f_mkfs("0:", &opt, work, sizeof work) == FR_OK);
    CHECK(f_mount(&fs, "0:", 1) == FR_OK);
    CHECK(f_open(&f, name, FA_CREATE_ALWAYS | FA_WRITE) == FR_OK);
    CHECK(f_write(&f, "Full", 4, &n) == FR_OK && n == 4);
    CHECK(f_close(&f) == FR_OK);
    CHECK(f_mount(NULL, "0:", 0) == FR_OK);
    CHECK(f_mount(&fs, "0:", 1) == FR_OK);
    CHECK(f_open(&f, name, FA_READ) == FR_OK);
    CHECK(f_read(&f, work, 4, &n) == FR_OK && n == 4);
    CHECK(f_close(&f) == FR_OK);
    CHECK(f_mount(NULL, "0:", 0) == FR_OK);
    fwrite(work, 1, n, stdout);
    return 0;
}
