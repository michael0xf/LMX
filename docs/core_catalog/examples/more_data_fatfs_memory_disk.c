#include <assert.h>
#include <stdio.h>
#include "more_data_fatfs_disk.h"

int main(void)
{
    FATFS filesystem;
    FIL file;
    MKFS_PARM options = {0};
    unsigned char work[4096];
    char output[6] = {0};
    UINT transferred = 0;
    options.fmt = FM_FAT | FM_SFD;
    memset(more_data_disk, 0, sizeof more_data_disk);
    assert(f_mkfs("0:", &options, work, sizeof work) == FR_OK);
    assert(f_mount(&filesystem, "0:", 1) == FR_OK);
    assert(f_open(&file, "0:/VALUE.TXT", FA_CREATE_ALWAYS | FA_WRITE) == FR_OK);
    assert(f_write(&file, "hello", 5, &transferred) == FR_OK && transferred == 5);
    assert(f_close(&file) == FR_OK && f_mount(NULL, "0:", 0) == FR_OK);
    assert(f_mount(&filesystem, "0:", 1) == FR_OK);
    assert(f_open(&file, "0:/VALUE.TXT", FA_READ) == FR_OK);
    assert(f_read(&file, output, 5, &transferred) == FR_OK && transferred == 5);
    assert(strcmp(output, "hello") == 0);
    assert(f_close(&file) == FR_OK && f_mount(NULL, "0:", 0) == FR_OK);
    puts("FAT memory disk VALUE.TXT: hello");
    return 0;
}
