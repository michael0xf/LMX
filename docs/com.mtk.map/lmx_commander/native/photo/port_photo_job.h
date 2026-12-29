#ifndef NC_PORT_PHOTO_JOB_H
#define NC_PORT_PHOTO_JOB_H

#include "port_photo.h"

typedef struct NcPhotoJob NcPhotoJob;

/* One Commander actor submits the work and consumes each handle exactly
 * once, by take after ready or by cancel at any time. start always consumes
 * the malloc-owned input. Poll ready once per UI tick. After cancellation
 * a poll can dispatch a deferred conversion when the previous call returns.
 * A non-NULL result belongs to the caller of take. */
NcPhotoJob *nc_ph_start(unsigned char *input, int bytes, int edge, int format);
typedef struct {
    int w, h, clear, partial, opaque;
    int red, green, blue;
} NcPhotoStats;

/* A read-only job owns the input just like conversion. After ready, borrow
 * its statistics until nc_ph_cancel releases the job (including on error). */
NcPhotoJob *nc_ph_inspect(unsigned char *input, int bytes);
NcPhotoStats *nc_ph_stats(NcPhotoJob *job);
int nc_ph_ready(NcPhotoJob *job);
NcPhoto *nc_ph_take(NcPhotoJob *job);
void nc_ph_cancel(NcPhotoJob *job);

/* Only the TinyCC terminal shares a codec budget with QR and PDF. Its owner
 * checks this before dispatching more codec work, even after cancellation. */
int nc_ph_inflight(void);

#endif
