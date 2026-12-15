#ifndef MORE_DATA_FATFS_DISK_H
#define MORE_DATA_FATFS_DISK_H
#include <string.h>
#include "ff.h"
#include "diskio.h"
#define MORE_DATA_SECTORS 4096u
static unsigned char more_data_disk[MORE_DATA_SECTORS * 512u];
DSTATUS disk_initialize(BYTE drive) { return drive ? STA_NOINIT : 0; }
DSTATUS disk_status(BYTE drive) { return drive ? STA_NOINIT : 0; }
DRESULT disk_read(BYTE drive, BYTE *buffer, LBA_t sector, UINT count)
{ if (drive || sector >= MORE_DATA_SECTORS || count > MORE_DATA_SECTORS - sector) return RES_PARERR; memcpy(buffer, more_data_disk + (size_t)sector * 512, (size_t)count * 512); return RES_OK; }
DRESULT disk_write(BYTE drive, const BYTE *buffer, LBA_t sector, UINT count)
{ if (drive || sector >= MORE_DATA_SECTORS || count > MORE_DATA_SECTORS - sector) return RES_PARERR; memcpy(more_data_disk + (size_t)sector * 512, buffer, (size_t)count * 512); return RES_OK; }
DRESULT disk_ioctl(BYTE drive, BYTE command, void *buffer)
{
    if (drive) return RES_PARERR;
    switch (command) {
    case CTRL_SYNC: return RES_OK;
    case GET_SECTOR_COUNT: *(LBA_t *)buffer = MORE_DATA_SECTORS; return RES_OK;
    case GET_SECTOR_SIZE: *(WORD *)buffer = 512; return RES_OK;
    case GET_BLOCK_SIZE: *(DWORD *)buffer = 1; return RES_OK;
    default: return RES_PARERR;
    }
}
#endif
