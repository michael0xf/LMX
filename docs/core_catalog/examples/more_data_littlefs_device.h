#ifndef MORE_DATA_LITTLEFS_DEVICE_H
#define MORE_DATA_LITTLEFS_DEVICE_H
#include <string.h>
#include "lfs.h"
static unsigned char more_data_lfs_flash[32 * 512];
static int more_data_lfs_read(const struct lfs_config *config, lfs_block_t block, lfs_off_t offset, void *buffer, lfs_size_t size)
{
    if (block >= config->block_count || offset > config->block_size || size > config->block_size - offset) return LFS_ERR_IO;
    memcpy(buffer, more_data_lfs_flash + block * config->block_size + offset, size); return 0;
}
static int more_data_lfs_program(const struct lfs_config *config, lfs_block_t block, lfs_off_t offset, const void *buffer, lfs_size_t size)
{
    const unsigned char *bytes = buffer; lfs_size_t i;
    if (block >= config->block_count || offset > config->block_size || size > config->block_size - offset) return LFS_ERR_IO;
    for (i = 0; i < size; ++i) more_data_lfs_flash[block * config->block_size + offset + i] &= bytes[i];
    return 0;
}
static int more_data_lfs_erase(const struct lfs_config *config, lfs_block_t block)
{ if (block >= config->block_count) return LFS_ERR_IO; memset(more_data_lfs_flash + block * config->block_size, 255, config->block_size); return 0; }
static int more_data_lfs_sync(const struct lfs_config *config) { (void)config; return 0; }
static const struct lfs_config more_data_lfs_config = {
    .read = more_data_lfs_read, .prog = more_data_lfs_program, .erase = more_data_lfs_erase, .sync = more_data_lfs_sync,
    .read_size = 16, .prog_size = 16, .block_size = 512, .block_count = 32, .block_cycles = 100, .cache_size = 64, .lookahead_size = 16
};
#endif
