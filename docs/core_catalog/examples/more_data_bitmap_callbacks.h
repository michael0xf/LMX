#ifndef MORE_DATA_BITMAP_CALLBACKS_H
#define MORE_DATA_BITMAP_CALLBACKS_H
#include <stdlib.h>
#include <stdint.h>
static void *more_data_bitmap_create(int width, int height, unsigned state)
{ (void)state; return width > 0 && height > 0 && width <= 1024 && height <= 1024 ? calloc((size_t)width * (size_t)height, 4) : NULL; }
static void *more_data_gif_bitmap_create(int width, int height)
{ return more_data_bitmap_create(width, height, 0); }
static unsigned char *more_data_bitmap_buffer(void *bitmap) { return bitmap; }
static uint8_t more_data_bmp[] = {
  66,77,58,0,0,0,0,0,0,0,54,0,0,0,40,0,0,0,1,0,0,0,1,0,0,0,1,0,24,0,
  0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,255,0};
static const uint8_t more_data_gif[] = {
  71,73,70,56,57,97,1,0,1,0,128,0,0,0,0,0,255,0,0,44,0,0,0,0,1,0,1,0,0,2,2,76,1,0,59};
#endif
