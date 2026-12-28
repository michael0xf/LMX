#ifndef NC_AUDIO_EDIT_H
#define NC_AUDIO_EDIT_H

#include "port_audio_edit_api.h"
#include "../tables/port_table_file.h"
#include <limits.h>

typedef struct {
    NcAuPcm pcm;
    int refs;
    CmdFsStat stamp;
    char *path;
} NcAuSource;

static NcAuSource *nc_au_new(void) {
    NcAuSource *s=calloc(1,sizeof *s);
    if (s) s->refs=1;
    return s;
}
static void nc_au_drop(NcAuSource *s) {
    if (!s || --s->refs) return;
    free(s->pcm.samples);
    free(s->path);
    free(s);
}
static NcAuSource *nc_au_file(const char *path,int remaining) {
    if (!path) return NULL;
    NcAuSource *s=nc_au_new();
    if (!s) return NULL;
    s->pcm.budget=remaining;
    FILE *f=nc_tf_stream(nc_tf_source(path),"rb");
    if (f) {
        int fd=fileno(f);
        CmdFsStat end;
        int ok=(s->path=strdup(path)) && !fstat(fd,&s->stamp) &&
            s->stamp.st_size>0 && s->stamp.st_size<=INT_MAX &&
            nc_au_decode(f,&s->pcm) && !fstat(fd,&end) && nm_equal(&s->stamp,&end);
        if (!fclose(f) && ok && nc_tf_current(&s->stamp,path)) return s;
    }
    nc_au_drop(s);
    return NULL;
}
static int nc_au_same(NcAuSource *s,const char *path) {
    CmdFsStat st;
    return s && s->path && path && (!strcmp(s->path,path) ||
        (nc_tf_version(path,&st) && nm_identity(&s->stamp,&st)));
}
static int nc_au_slice(const NcAuSource *s,int start,int count,float *out) {
    if (!s || !out || start<0 || count<0 || count>s->pcm.frames-start) return 0;
    memcpy(out,s->pcm.samples+start*s->pcm.channels,(size_t)count*s->pcm.channels*sizeof(float));
    return 1;
}
static NcAuSource *nc_au_make(const float *data,int count,int rate,int channels,int dstRate,int dstChannels,int remaining) {
    NcAuSource *s=nc_au_new();
    if (!s) return NULL;
    s->pcm.budget=remaining;
    if (nc_au_convert(&s->pcm,data,count,rate,channels,dstRate,dstChannels)) return s;
    nc_au_drop(s);
    return NULL;
}
static int nc_au_frames(const NcAuSource *s) { return s?s->pcm.frames:0; }
static int nc_au_rate(const NcAuSource *s) { return s?s->pcm.rate:0; }
static int nc_au_channels(const NcAuSource *s) { return s?s->pcm.channels:0; }

typedef struct {
    NcSheetTemp temp;
    CmdFsStat previous,*prior;
    FILE *stream;
    char *path;
    NcAuCodec *codec;
    int reading,failed,verified;
} NcAuWriter;

static void nc_au_cleanup(NcAuWriter *w) {
    if (!w) return;
    nc_au_release(w->codec);
    if (w->stream) fclose(w->stream);
    nc_tf_release(&w->temp);
    free(w->path);
    free(w);
}
static NcAuWriter *nc_au_begin(const char *path,CmdFsStat *stamp,int rate,int channels,int frames) {
    NcAuWriter *w=calloc(1,sizeof *w);
    if (!w) return NULL;
    w->temp.parent=w->temp.dir=-1;
    if (stamp) { w->previous=*stamp; w->prior=&w->previous; }
    if (path && (w->path=strdup(path)) &&
        nc_tf_begin(&w->temp,path,w->prior)==1 && (w->stream=nc_tf_create(&w->temp,w->prior)) &&
        (w->codec=nc_au_encoder(w->stream,rate,channels,frames))) return w;
    nc_au_cleanup(w);
    return NULL;
}
static int nc_au_check(NcAuWriter *w) {
    if (!w || w->failed) return 0;
    if (w->verified) return 1;
    w->failed=1;
    if (!w->reading) {
        if (!nc_au_seal(w->codec) || ferror(w->stream)) return 0;
        FILE *f=w->stream;
        w->stream=NULL;
        if (fclose(f)) return 0;
        w->stream=nc_tf_stream(nc_tf_reopen(&w->temp),"rb");
        if (!w->stream) return 0;
        w->reading=1;
    }
    int rc=nc_au_verify(w->codec,w->stream);
    if (!rc) return 0;
    if (rc==1) {
        FILE *f=w->stream;
        w->stream=NULL;
        if (fclose(f)) return 0;
        w->verified=1;
    }
    w->failed=0;
    return rc;
}

#endif
