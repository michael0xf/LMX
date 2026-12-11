#ifndef MORE_DATA_SPIFFS_DEVICE_H
#define MORE_DATA_SPIFFS_DEVICE_H
#include <string.h>
#include "spiffs.h"
static unsigned char more_data_spiffs_flash[128 * 1024];
static s32_t more_data_spiffs_read(spiffs *filesystem, u32_t address, u32_t size, u8_t *buffer)
{ (void)filesystem; if (address > sizeof more_data_spiffs_flash || size > sizeof more_data_spiffs_flash - address) return -1; memcpy(buffer, more_data_spiffs_flash + address, size); return SPIFFS_OK; }
static s32_t more_data_spiffs_write(spiffs *filesystem, u32_t address, u32_t size, u8_t *buffer)
{ u32_t i; (void)filesystem; if (address > sizeof more_data_spiffs_flash || size > sizeof more_data_spiffs_flash - address) return -1; for (i = 0; i < size; ++i) more_data_spiffs_flash[address + i] &= buffer[i]; return SPIFFS_OK; }
static s32_t more_data_spiffs_erase(spiffs *filesystem, u32_t address, u32_t size)
{ (void)filesystem; if (address > sizeof more_data_spiffs_flash || size > sizeof more_data_spiffs_flash - address) return -1; memset(more_data_spiffs_flash + address, 255, size); return SPIFFS_OK; }
#endif
