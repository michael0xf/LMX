#ifndef NC_IMAGE_STATS_H
#define NC_IMAGE_STATS_H
#include <port_byte_diff.h>
#include <photo/port_photo_job.h>
#include <gui/image.h>

/* Separate read cache and version for each page. The worker receives
 * ownership of the bytes only, never an address in the page. */
typedef struct {
    NcBd *source;
    unsigned char *input;
    int used;
    NcPhotoJob *job;
    NcPhotoStats *stats;
    char *error;
} NcImageSide;
#endif
