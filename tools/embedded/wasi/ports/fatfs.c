/* One caller-owned image per WASM instance. Keep the buffer allocated from
 * attach through detach. The image can be saved or restored by the caller. */
#include "ff.h"
#include "diskio.h"
#include <string.h>

#if FF_VOLUMES != 1 || FF_MIN_SS != 512 || FF_MAX_SS != 512
#error "Adjust the WASI FatFs image format to the new FatFs profile"
#endif

static BYTE *image;
static LBA_t sectors;
static FATFS fs;

DSTATUS disk_initialize(BYTE drive) {
    return drive || !image ? STA_NOINIT : 0;
}

DSTATUS disk_status(BYTE drive) {
    return disk_initialize(drive);
}

DRESULT disk_read(BYTE drive, BYTE *data, LBA_t sector, UINT count) {
    if (disk_status(drive)) return RES_NOTRDY;
    if (!data || !count || sector >= sectors || count > sectors - sector) return RES_PARERR;
    memmove(data, image + (size_t)sector * 512, (size_t)count * 512);
    return RES_OK;
}

DRESULT disk_write(BYTE drive, const BYTE *data, LBA_t sector, UINT count) {
    if (disk_status(drive)) return RES_NOTRDY;
    if (!data || !count || sector >= sectors || count > sectors - sector) return RES_PARERR;
    memmove(image + (size_t)sector * 512, data, (size_t)count * 512);
    return RES_OK;
}

DRESULT disk_ioctl(BYTE drive, BYTE command, void *data) {
    if (disk_status(drive)) return RES_NOTRDY;
    if (command == CTRL_SYNC) return RES_OK; /* Synchronous RAM writes. */
    if (!data) return RES_PARERR;
    switch (command) {
    case GET_SECTOR_COUNT: *(LBA_t *)data = sectors; return RES_OK;
    case GET_SECTOR_SIZE: *(WORD *)data = 512; return RES_OK;
    case GET_BLOCK_SIZE: *(DWORD *)data = 1; return RES_OK;
    default: return RES_PARERR;
    }
}

size_t lmx_fat_file_size(void) { return sizeof(FIL); }

FRESULT lmx_fat_detach(void) {
    FRESULT result = f_mount(NULL, "0:", 0);
    if (result == FR_OK) {
        image = NULL;
        sectors = 0;
    }
    return result;
}

FRESULT lmx_fat_attach(BYTE *bytes, size_t size, int format) {
    if (image || !bytes || !size || size % 512 || format < 0 || format > 2)
        return FR_INVALID_PARAMETER;
    image = bytes;
    sectors = size / 512;
    FRESULT result = FR_OK;
    if (format) {
        BYTE temp[4096];
        MKFS_PARM options = { .fmt = (format == 1 ? FM_FAT : FM_EXFAT) | FM_SFD };
        result = f_mkfs("0:", &options, temp, sizeof temp);
    }
    if (result == FR_OK) result = f_mount(&fs, "0:", 1);
    if (result != FR_OK) lmx_fat_detach();
    return result;
}
