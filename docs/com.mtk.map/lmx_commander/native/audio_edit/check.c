/* Linux regression. The null device uses the same callback and ring as the
 * window. Silent MPEG frames are the fixture used by tests/apps.lm2. */
#ifndef LMX_TEST_AUDIO
#error Run this check with the miniaudio null backend only
#endif
#include "port_audio_edit.h"
#include "../port_apps.h"
#include <assert.h>
#include <math.h>

static void roundtrip(const char *path,const char *alias) {
    static float mono[44100];
    for (int i=0;i<44100;i++) mono[i]=(float)(0.25*sin(2*3.141592653589793*750*i/44100));
    assert(!nc_au_make(mono,44100,44100,1,48000,2,95999));
    NcAuSource *converted=nc_au_make(mono,44100,44100,1,48000,2,96000);
    assert(converted && nc_au_frames(converted)==48000 && nc_au_channels(converted)==2);
    const float *pcm=converted->pcm.samples;
    int crossings=0;
    for (int i=0;i<48000;i++) {
        assert(pcm[2*i]==pcm[2*i+1]);
        if (i && pcm[2*i-2]<=0 && pcm[2*i]>0) crossings++;
    }
    assert(crossings>=749 && crossings<=751);
    float stereo[]={1.0f,0.0f,-0.75f,0.25f};
    NcAuSource *down=nc_au_make(stereo,2,48000,2,48000,1,2);
    float out[2]={0};
    assert(down && nc_au_slice(down,0,2,out));
    assert(out[0]==0.5f && out[1]==-0.25f);
    nc_au_drop(down);

    NcAuWriter *w=nc_au_begin(path,NULL,48000,2,48000);
    assert(w && nc_au_feed(w->codec,pcm,48000,1.0));
    int rc=2,calls=0;
    while (rc==2) { rc=nc_au_check(w); calls++; }
    assert(rc==1 && calls==12 && nc_tf_commit(&w->temp,w->path,w->prior)==1);
    nc_au_cleanup(w);
    NcAuSource *saved=nc_au_file(path,INT_MAX);
    assert(saved && nc_au_rate(saved)==48000 && nc_au_channels(saved)==2 && nc_au_frames(saved)==48000);
    for (int i=0;i<96000;i++) assert(fabs(saved->pcm.samples[i]-pcm[i])<=1.0/32768);
    assert(!link(path,alias) && nc_au_same(saved,alias) && !unlink(alias));
    CmdFsStat *stamp=nc_tf_capture(path);
    assert(stamp);

    w=nc_au_begin(path,stamp,48000,2,48000);
    assert(w && nc_au_feed(w->codec,pcm,4096,1.0));
    nc_au_cleanup(w);
    assert(nc_tf_current(stamp,path));
    w=nc_au_begin(path,stamp,48000,2,48000);
    assert(w && nc_au_feed(w->codec,pcm,48000,0.5) && nc_au_check(w)==2);
    nc_au_cleanup(w);
    assert(nc_tf_current(stamp,path));
    w=nc_au_begin(path,stamp,48000,2,48000);
    assert(w && !nc_au_feed(w->codec,pcm,48000,8.0) && !nc_au_check(w));
    nc_au_cleanup(w);
    assert(nc_tf_current(stamp,path));

    /* Alter the PCM without altering the header or file length. */
    w=nc_au_begin(path,stamp,48000,2,48000);
    assert(w && nc_au_feed(w->codec,pcm,48000,0.75) && !fflush(w->stream));
    int fd=openat(w->temp.dir,"sheet",O_WRONLY|O_CLOEXEC|O_NOFOLLOW);
    assert(fd>=0 && pwrite(fd,"xx",2,4096)==2 && !close(fd));
    while ((rc=nc_au_check(w))==2) {}
    assert(!rc);
    nc_au_cleanup(w);
    assert(nc_tf_current(stamp,path));
    free(stamp);

    FILE *full=fopen("/dev/full","wb");
    assert(full);
    NcAuCodec *sink=nc_au_encoder(full,48000,2,48000);
    assert(!sink || !nc_au_feed(sink,pcm,48000,1.0));
    nc_au_release(sink);
    fclose(full);
    assert(!nc_au_device(0,2) && !nc_au_alive(NULL));
    NcAuStream *device=nc_au_device(48000,2);
    assert(device && nc_au_alive(device) && nc_au_room(device)==8192);
    assert(!nc_au_push(device,pcm,8193,1.0));
    int sent=0;
    for (int pass=0;pass<500 && sent<24000;pass++) {
        int n=nc_au_room(device);
        if (n>2001) n=2001;
        if (n>0) {
            assert(nc_au_push(device,pcm+2*sent,n,1.0));
            sent+=n;
        }
        usleep(2000);
    }
    assert(sent>=24000);
    for (int pass=0;pass<500 && nc_au_pending(device);pass++) usleep(2000);
    assert(!nc_au_pending(device) && nc_au_alive(device));
    nc_au_stop(device);
    nc_au_drop(saved);
    nc_au_drop(converted);
    assert(!unlink(path));
}
static void silence(const char *path) {
    FILE *f=fopen(path,"wb");
    unsigned char frame[104]={255,251,16,196};
    assert(f);
    for (int i=0;i<230;i++) assert(fwrite(frame,1,sizeof frame,f)==sizeof frame);
    assert(!fclose(f));
    NcAuSource *mp3=nc_au_file(path,INT_MAX);
    assert(mp3 && nc_au_frames(mp3)>220500 && nc_au_rate(mp3)==44100 && nc_au_channels(mp3)==1);
    for (int i=0;i<mp3->pcm.frames;i++) assert(mp3->pcm.samples[i]==0);
    nc_au_drop(mp3);
    assert(!unlink(path));
}
int main(int argc,char **argv) {
    char wav[4096],alias[4096],mp3[4096];
    assert(argc==2 && argv[1][0]=='/');
    snprintf(wav,sizeof wav,"%s/result.wav",argv[1]);
    snprintf(alias,sizeof alias,"%s/alias.wav",argv[1]);
    snprintf(mp3,sizeof mp3,"%s/empty.mp3",argv[1]);
    roundtrip(wav,alias);
    silence(mp3);
    puts("PASS Audio WAV/MP3, channels, rate, ring, cancellation, readback and failed writes");
    return 0;
}
