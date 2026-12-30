#ifndef LMX_DOS_PLAYER_H
#define LMX_DOS_PLAYER_H
/* Stream the MP3 entries selected by CommanderTools without retaining
   the whole track. dr_mp3 is compiled once in the common editor library. */
#define DR_MP3_NO_STDIO
#define DR_MP3_NO_SIMD
#include "../../../../../../../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h"
#include <limits.h>

typedef struct {
    drmp3 mp3;
    FILE *file;
    SbStream *stream;
    drmp3_uint64 frames,position;
    int ended;
    float block[4096*2];
} SbPlayer;
static size_t sb_read_mp3(void *file,void *data,size_t bytes) {
    return fread(data,1,bytes,file);
}
static drmp3_bool32 sb_seek_mp3(void *file,int delta,drmp3_seek_origin from) {
    return !fseek(file,delta,from==DRMP3_SEEK_SET?SEEK_SET:from==DRMP3_SEEK_CUR?SEEK_CUR:SEEK_END);
}
static drmp3_bool32 sb_tell_mp3(void *file,drmp3_int64 *offset) {
    long result=ftell(file);
    if (result<0) return 0;
    *offset=result;
    return 1;
}
int nc_sb_at_end(void *player) {
    SbPlayer *p=player;
    if (!p || !nc_sb_alive(p->stream)) return 1;
    while (!p->ended) {
        int room=nc_sb_room(p->stream);
        if (room<1) break;
        int n=(int)drmp3_read_pcm_frames_f32(&p->mp3,room,p->block);
        if (n<room) p->ended=1;
        if (!n) break;
        if (!nc_sb_push(p->stream,p->block,n,1)) return 1;
        p->position+=n;
    }
    return p->ended && !nc_sb_pending(p->stream);
}
static drmp3_uint64 sb_position(SbPlayer *p) {
    drmp3_uint64 queued=nc_sb_pending(p->stream);
    return queued>p->position?0:p->position-queued;
}
int nc_sb_milliseconds(void *player,int duration) {
    SbPlayer *p=player;
    if (!p) return 0;
    drmp3_uint64 ms=(duration?p->frames:sb_position(p))*1000/p->mp3.sampleRate;
    return ms>INT_MAX?INT_MAX:(int)ms;
}
int nc_sb_pause(void *player) {
    SbPlayer *p=player;
    if (!p || !p->stream) return -1;
    p->position=sb_position(p);
    nc_sb_stop(p->stream);
    p->stream=NULL;
    return 0;
}
int nc_sb_start(void *player) {
    SbPlayer *p=player;
    if (!p || p->stream || !drmp3_seek_to_pcm_frame(&p->mp3,p->position)) return -1;
    p->stream=nc_sb_device(p->mp3.sampleRate,p->mp3.channels);
    p->ended=0;
    if (!p->stream || nc_sb_at_end(p)) {
        nc_sb_stop(p->stream);
        p->stream=NULL;
        return -1;
    }
    return 0;
}
int nc_sb_seek(void *player,int position) {
    SbPlayer *p=player;
    if (!p || position<0) return -1;
    drmp3_uint64 frame=(drmp3_uint64)position*p->mp3.sampleRate/1000;
    if (p->frames && frame>p->frames) return -1;
    int playing=p->stream!=NULL;
    if (playing) nc_sb_pause(p);
    p->position=frame;
    return playing?nc_sb_start(p):0;
}
void nc_sb_close(void *player) {
    SbPlayer *p=player;
    if (!p) return;
    nc_sb_stop(p->stream);
    drmp3_uninit(&p->mp3);
    fclose(p->file);
    free(p);
}
void *nc_sb_open(int fd) {
    if (fd<0) return NULL;
    SbPlayer *p=calloc(1,sizeof *p);
    if (!p) return NULL;
    int copy=dup(fd);
    if (copy>=0) p->file=fdopen(copy,"rb");
    if (!p->file) { if (copy>=0) close(copy); free(p); return NULL; }
    if (!drmp3_init(&p->mp3,sb_read_mp3,sb_seek_mp3,sb_tell_mp3,NULL,p->file,NULL)) {
        fclose(p->file);
        free(p);
        return NULL;
    }
    p->frames=drmp3_get_pcm_frame_count(&p->mp3);
    if (nc_sb_start(p)) { nc_sb_close(p); return NULL; }
    return p;
}
#endif
