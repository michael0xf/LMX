#ifndef NC_PHOTO_ROWS_H
#define NC_PHOTO_ROWS_H
#include <photo/port_photo.h>
#include <photo/port_photo_job.h>
typedef struct {
    int status, w, h, width, height, size;
} NcPhotoRow;
static NcPhotoRow *nc_ph_row(NcPhotoRow *rows, int i) { return rows+i; }
#ifdef NC_PHOTO_WEBP
#define NC_PHOTO_FORMATS 3
#else
#define NC_PHOTO_FORMATS 2
#endif
#endif
