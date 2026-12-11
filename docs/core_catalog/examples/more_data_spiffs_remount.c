#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "more_data_spiffs_device.h"

int main(void)
{
    spiffs filesystem;
    spiffs_config options;
    spiffs_file file;
    unsigned char work[512];
    char output[6] = {0};
    void *descriptors = malloc(4096), *cache = malloc(4096);
    assert(descriptors != NULL && cache != NULL);
    memset(&filesystem, 0, sizeof filesystem); memset(&options, 0, sizeof options);
    memset(more_data_spiffs_flash, 255, sizeof more_data_spiffs_flash);
    options.phys_size = sizeof more_data_spiffs_flash; options.phys_erase_block = 4096;
    options.log_block_size = 4096; options.log_page_size = 256;
    options.hal_read_f = more_data_spiffs_read; options.hal_write_f = more_data_spiffs_write;
    options.hal_erase_f = more_data_spiffs_erase;
    assert(SPIFFS_mount(&filesystem, &options, work, descriptors, 4096, cache, 4096, NULL) == SPIFFS_ERR_NOT_A_FS);
    assert(SPIFFS_format(&filesystem) == SPIFFS_OK);
    assert(SPIFFS_mount(&filesystem, &options, work, descriptors, 4096, cache, 4096, NULL) == SPIFFS_OK);
    file = SPIFFS_open(&filesystem, "sample", SPIFFS_CREAT | SPIFFS_RDWR, 0); assert(file >= 0);
    assert(SPIFFS_write(&filesystem, file, "flash", 5) == 5);
    assert(SPIFFS_close(&filesystem, file) == SPIFFS_OK); SPIFFS_unmount(&filesystem);
    assert(SPIFFS_mount(&filesystem, &options, work, descriptors, 4096, cache, 4096, NULL) == SPIFFS_OK);
    file = SPIFFS_open(&filesystem, "sample", SPIFFS_RDONLY, 0); assert(file >= 0);
    assert(SPIFFS_read(&filesystem, file, output, 5) == 5 && strcmp(output, "flash") == 0);
    assert(SPIFFS_close(&filesystem, file) == SPIFFS_OK); SPIFFS_unmount(&filesystem);
    free(cache); free(descriptors);
    puts("SPIFFS after remount: flash");
    return 0;
}
