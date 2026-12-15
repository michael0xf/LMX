#include <assert.h>
#include <stdio.h>
#include "more_data_littlefs_device.h"

int main(void)
{
    lfs_t filesystem;
    lfs_file_t file;
    char output[7] = {0};
    memset(more_data_lfs_flash, 255, sizeof more_data_lfs_flash);
    assert(lfs_format(&filesystem, &more_data_lfs_config) == 0);
    assert(lfs_mount(&filesystem, &more_data_lfs_config) == 0);
    assert(lfs_file_open(&filesystem, &file, "sample", LFS_O_CREAT | LFS_O_WRONLY) == 0);
    assert(lfs_file_write(&filesystem, &file, "abc123", 6) == 6);
    assert(lfs_file_close(&filesystem, &file) == 0 && lfs_unmount(&filesystem) == 0);
    assert(lfs_mount(&filesystem, &more_data_lfs_config) == 0);
    assert(lfs_file_open(&filesystem, &file, "sample", LFS_O_RDONLY) == 0);
    assert(lfs_file_read(&filesystem, &file, output, 6) == 6 && strcmp(output, "abc123") == 0);
    assert(lfs_file_close(&filesystem, &file) == 0 && lfs_unmount(&filesystem) == 0);
    puts("littlefs after remount: abc123");
    return 0;
}
