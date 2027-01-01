/* SPDX-License-Identifier: 0BSD
 * Based on the collection's storage_extra/tests/fatfs.c.
 * Drive 0 is a volatile volume, deliberately independent of host devices.
 */
#include "ff.h"
#include "diskio.h"
#include <string.h>

#define SECTORS 16384u
#define SECTOR_BYTES 512u
static BYTE disk[SECTORS * SECTOR_BYTES];

DSTATUS disk_status(BYTE drive)
{
    return drive ? STA_NOINIT : 0;
}

DSTATUS disk_initialize(BYTE drive)
{
    return disk_status(drive);
}

DRESULT disk_read(BYTE drive, BYTE *data, LBA_t sector, UINT count)
{
    if (drive || !data || !count || sector >= SECTORS || count > SECTORS - sector)
        return RES_PARERR;
    memcpy(data, disk + sector * SECTOR_BYTES, count * SECTOR_BYTES);
    return RES_OK;
}

DRESULT disk_write(BYTE drive, const BYTE *data, LBA_t sector, UINT count)
{
    if (drive || !data || !count || sector >= SECTORS || count > SECTORS - sector)
        return RES_PARERR;
    memcpy(disk + sector * SECTOR_BYTES, data, count * SECTOR_BYTES);
    return RES_OK;
}

DRESULT disk_ioctl(BYTE drive, BYTE cmd, void *data)
{
    if (drive || (!data && cmd != CTRL_SYNC))
        return RES_PARERR;
    switch (cmd) {
    case CTRL_SYNC: break;
    case GET_SECTOR_COUNT: *(LBA_t *)data = SECTORS; break;
    case GET_SECTOR_SIZE: *(WORD *)data = SECTOR_BYTES; break;
    case GET_BLOCK_SIZE: *(DWORD *)data = 1; break;
    default: return RES_PARERR;
    }
    return RES_OK;
}
