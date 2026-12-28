#ifndef NC_AUDIO_EDIT_API_H
#define NC_AUDIO_EDIT_API_H
#include <stdio.h>
#include <stdint.h>

/* Only the editor owns decoded samples and the WAVE writer. File names
 * and descriptors never pass to a codec. The output device borrows only
 * complete blocks, via a separate single-producer single-consumer ring. */
typedef struct {
    int frames, channels, rate, budget;
    float *samples;
} NcAuPcm;
typedef struct NcAuCodec NcAuCodec;
typedef struct NcAuStream NcAuStream;

int nc_au_decode(FILE *,NcAuPcm *);
int nc_au_length(int,int,int);
int nc_au_convert(NcAuPcm *,const float *,int,int,int,int,int);
NcAuCodec *nc_au_encoder(FILE *,int,int,int);
int nc_au_feed(NcAuCodec *,const float *,int,double);
int nc_au_seal(NcAuCodec *);
int nc_au_verify(NcAuCodec *,FILE *);
void nc_au_release(NcAuCodec *);
NcAuStream *nc_au_device(int,int);
int nc_au_alive(NcAuStream *);
int nc_au_room(NcAuStream *);
int nc_au_pending(NcAuStream *);
int nc_au_push(NcAuStream *,const float *,int,double);
void nc_au_stop(NcAuStream *);
#endif
