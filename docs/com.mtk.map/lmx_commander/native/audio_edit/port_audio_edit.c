#include "port_audio_edit_api.h"
#include <limits.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>

#define DR_WAV_IMPLEMENTATION
#define DR_WAV_NO_STDIO
#include <dr_wav.h>
#define DR_MP3_IMPLEMENTATION
#define DR_MP3_NO_STDIO
#define DR_MP3_NO_SIMD
#include <dr_mp3.h>

#ifndef NC_NO_AUDIO
/* Keep the ABI in step with port_apps.h. The window and the null backend
 * link its existing implementation. Terminal editing needs only the
 * converter, with all device backends and threading compiled out. */
#define MA_NO_WAV
#define MA_NO_FLAC
#define MA_NO_ENCODING
#define MA_NO_SSE2
#define MA_NO_AVX2
#define MA_NO_AVX512
#define MA_NO_NEON
#ifdef LMX_TEST_AUDIO
#define MA_ENABLE_ONLY_SPECIFIC_BACKENDS
#define MA_ENABLE_NULL
#endif
#if !defined(NC_AUDIO) && !defined(LMX_TEST_AUDIO)
#define MA_NO_DEVICE_IO
#define MA_NO_DECODING
#define MA_NO_ENGINE
#define MA_NO_NODE_GRAPH
#define MA_NO_GENERATION
#define MA_NO_RESOURCE_MANAGER
#define MA_NO_THREADING
#define MINIAUDIO_IMPLEMENTATION
#endif
#include <miniaudio.h>
#endif

#define NC_AU_SAMPLES (67108864U)
static int nc_au_format(unsigned rate,unsigned channels) {
    return rate && rate<=768000 && (channels==1 || channels==2);
}
static int nc_au_alloc(NcAuPcm *p,uint64_t frames,unsigned rate,unsigned channels) {
    if (!nc_au_format(rate,channels) || !frames || frames>NC_AU_SAMPLES/channels ||
        p->budget<1 || frames>(unsigned)p->budget/channels)
        return 0;
    p->frames=(int)frames;
    p->channels=(int)channels;
    p->rate=(int)rate;
    p->samples=malloc((size_t)frames*channels*sizeof(float));
    return p->samples!=NULL;
}
static size_t nc_au_read(void *stream,void *dst,size_t n) {
    return fread(dst,1,n,(FILE *)stream);
}
static drwav_bool32 nc_au_wav_seek(void *f,int delta,drwav_seek_origin whence) {
    return !fseek(f,delta,whence==DRWAV_SEEK_SET?SEEK_SET:whence==DRWAV_SEEK_CUR?SEEK_CUR:SEEK_END);
}
static drmp3_bool32 nc_au_mp3_seek(void *f,int delta,drmp3_seek_origin whence) {
    return !fseek(f,delta,whence==DRMP3_SEEK_SET?SEEK_SET:whence==DRMP3_SEEK_CUR?SEEK_CUR:SEEK_END);
}
static drwav_bool32 nc_au_wav_tell(void *f,drwav_int64 *where) {
    *where=ftell(f);
    return *where>=0;
}
static drmp3_bool32 nc_au_mp3_tell(void *f,drmp3_int64 *where) {
    *where=ftell(f);
    return *where>=0;
}
static int nc_au_finite(NcAuPcm *p) {
    for (int i=0;i<p->frames*p->channels;i++) if (!isfinite(p->samples[i])) return 0;
    return 1;
}

int nc_au_decode(FILE *f,NcAuPcm *p) {
    drwav wav;
    int ok=0;
    if (!f || !p) return 0;
    if (drwav_init(&wav,nc_au_read,nc_au_wav_seek,nc_au_wav_tell,f,NULL)) {
        if (nc_au_alloc(p,wav.totalPCMFrameCount,wav.sampleRate,wav.channels))
            ok=drwav_read_pcm_frames_f32(&wav,wav.totalPCMFrameCount,p->samples)==wav.totalPCMFrameCount;
        if (drwav_uninit(&wav)!=DRWAV_SUCCESS) ok=0;
    } else {
        drmp3 mp3;
        if (ferror(f) || fseek(f,0,SEEK_SET) ||
            !drmp3_init(&mp3,nc_au_read,nc_au_mp3_seek,nc_au_mp3_tell,NULL,f,NULL)) return 0;
        drmp3_uint64 frames=drmp3_get_pcm_frame_count(&mp3);
        if (nc_au_alloc(p,frames,mp3.sampleRate,mp3.channels))
            ok=drmp3_read_pcm_frames_f32(&mp3,frames,p->samples)==frames;
        drmp3_uninit(&mp3);
    }
    return ok && !ferror(f) && nc_au_finite(p);
}

int nc_au_length(int count,int rate,int toRate) {
    if (count<1 || count>(int)NC_AU_SAMPLES || !nc_au_format(rate,1) || !nc_au_format(toRate,1)) return 0;
    uint64_t n=((uint64_t)count*toRate+rate/2)/rate;
    if (n>NC_AU_SAMPLES) return 0;
    return n?(int)n:1;
}
int nc_au_convert(NcAuPcm *p,const float *src,int count,int rate,int channels,int toRate,int toChannels) {
    int frames=nc_au_length(count,rate,toRate);
    if (!p || !src || !frames || !nc_au_format(rate,channels) || count>(int)NC_AU_SAMPLES/channels ||
        !nc_au_format(toRate,toChannels)) return 0;
    if (rate==toRate && channels==toChannels) {
        if (!nc_au_alloc(p,frames,rate,channels)) return 0;
        memcpy(p->samples,src,(size_t)count*channels*sizeof(float));
        return nc_au_finite(p);
    }
#ifdef NC_NO_AUDIO
    return 0;
#else
    if (!nc_au_alloc(p,frames,toRate,toChannels)) return 0;
    /* miniaudio's rectangular channel mix duplicates the mono sample and
     * averages left and right on downmix. Discard resampler latency and
     * extend the last input sample to the rounded half-open endpoint. */
    ma_data_converter_config cfg=ma_data_converter_config_init(ma_format_f32,ma_format_f32,
        channels,toChannels,rate,toRate);
    cfg.channelMixMode=ma_channel_mix_mode_rectangular;
    ma_data_converter cv;
    if (ma_data_converter_init(&cfg,NULL,&cv)!=MA_SUCCESS) return 0;
    float end[256],skip[256];
    for (int i=0;i<128;i++) for (int c=0;c<channels;c++)
        end[i*channels+c]=src[(count-1)*channels+c];
    ma_uint64 lead=ma_data_converter_get_output_latency(&cv);
    int in=0,out=0;
    while (out<frames) {
        int tail=in>=count;
        ma_uint64 got=tail?128:count-in;
        ma_uint64 wrote=lead?(lead<128?lead:128):(ma_uint64)(frames-out);
        if (ma_data_converter_process_pcm_frames(&cv,tail?end:src+in*channels,&got,
                lead?skip:p->samples+out*toChannels,&wrote)!=MA_SUCCESS || (!wrote && (!got || tail))) break;
        if (!tail) in+=(int)got;
        if (lead) lead-=wrote;
        else out+=(int)wrote;
    }
    ma_data_converter_uninit(&cv,NULL);
    return out==frames && nc_au_finite(p);
#endif
}

/* Check both the declared layout and the actual PCM stream during
 * readback. Each call verifies at most one block, including the last. */
struct NcAuCodec {
    drwav wav;
    int rate,channels,total,position;
    int writing,reading,failed,verified;
    uint64_t expected,actual;
};
static size_t nc_au_write(void *stream,const void *src,size_t n) {
    size_t done=fwrite(src,1,n,stream);
    return ferror((FILE *)stream)?0:done;
}
static uint64_t nc_au_digest(uint64_t h,const drwav_int16 *samples,int count) {
    for (int i=0;i<count;i++) h=(h^(uint16_t)samples[i])*UINT64_C(1099511628211);
    return h;
}
NcAuCodec *nc_au_encoder(FILE *f,int rate,int channels,int frames) {
    if (!f || !nc_au_format(rate,channels) || frames<1 || frames>(INT_MAX-44)/(2*channels)) return NULL;
    NcAuCodec *c=calloc(1,sizeof *c);
    if (!c) return NULL;
    c->rate=rate;
    c->channels=channels;
    c->total=frames;
    c->expected=c->actual=UINT64_C(14695981039346656037);
    drwav_data_format fmt={drwav_container_riff,DR_WAVE_FORMAT_PCM,(unsigned)channels,(unsigned)rate,16};
    c->writing=drwav_init_write_sequential_pcm_frames(&c->wav,&fmt,frames,nc_au_write,f,NULL);
    if (!c->writing) { free(c); return NULL; }
    return c;
}

int nc_au_feed(NcAuCodec *c,const float *input,int count,double gain) {
    drwav_int16 buf[8192];
    if (!c || !c->writing || c->failed) return 0;
    c->failed=1;
    if (!input || !isfinite(gain) || gain<0 || count<1 || count>c->total-c->position) return 0;
    while (count) {
        int n=count>4096?4096:count;
        int samples=n*c->channels;
        for (int i=0;i<samples;i++) {
            double v=input[i]*gain;
            if (!isfinite(v) || v>1.0000001 || v< -1.0000001) return 0;
            int k=(int)(v*32768.0+(v<0?-0.5:0.5));
            buf[i]=(drwav_int16)(k>32767?32767:k);
        }
        c->expected=nc_au_digest(c->expected,buf,samples);
        if (drwav_write_pcm_frames(&c->wav,n,buf)!=(unsigned)n) return 0;
        c->position+=n;
        input+=samples;
        count-=n;
    }
    c->failed=0;
    return 1;
}
int nc_au_seal(NcAuCodec *c) {
    if (!c || !c->writing || c->failed || c->position!=c->total) return 0;
    c->writing=0;
    c->position=0;
    return drwav_uninit(&c->wav)==DRWAV_SUCCESS;
}
int nc_au_verify(NcAuCodec *c,FILE *f) {
    drwav_int16 buf[8192];
    if (!c || !f || c->writing || c->failed) return 0;
    if (c->verified) return 1;
    c->failed=1;
    if (!c->reading) {
        if (!drwav_init(&c->wav,nc_au_read,nc_au_wav_seek,nc_au_wav_tell,f,NULL)) return 0;
        c->reading=1;
        if (c->wav.translatedFormatTag!=DR_WAVE_FORMAT_PCM || c->wav.bitsPerSample!=16 ||
            c->wav.totalPCMFrameCount!=(unsigned)c->total || c->wav.channels!=(unsigned)c->channels ||
            c->wav.sampleRate!=(unsigned)c->rate) return 0;
    }
    int n=c->total-c->position;
    if (n>4096) n=4096;
    if (drwav_read_pcm_frames_s16(&c->wav,n,buf)!=(unsigned)n || ferror(f)) return 0;
    c->actual=nc_au_digest(c->actual,buf,n*c->channels);
    c->position+=n;
    if (c->position==c->total) {
        c->reading=0;
        if (drwav_uninit(&c->wav)!=DRWAV_SUCCESS || c->expected!=c->actual) return 0;
        c->verified=1;
    }
    c->failed=0;
    return c->verified?1:2;
}
void nc_au_release(NcAuCodec *c) {
    if (!c) return;
    if (c->writing || c->reading) drwav_uninit(&c->wav);
    free(c);
}

#if !defined(NC_NO_AUDIO) && (defined(NC_AUDIO) || defined(LMX_TEST_AUDIO))
struct NcAuStream {
    ma_device device;
    ma_pcm_rb ring;
    int channels,started;
};

/* Callback owns only the ring's reading end. Never touch a document,
 * invoke a decoder, wait for the UI or allocate storage here. */
static void nc_au_callback(ma_device *device,void *out,const void *in,ma_uint32 frames) {
    NcAuStream *s=device->pUserData;
    float *p=out;
    (void)in;
    while (frames) {
        ma_uint32 part=frames;
        void *readable=NULL;
        if (ma_pcm_rb_acquire_read(&s->ring,&part,&readable)!=MA_SUCCESS || !part) break;
        memcpy(p,readable,(size_t)part*s->channels*sizeof(float));
        ma_pcm_rb_commit_read(&s->ring,part);
        frames-=part;
        p+=part*s->channels;
    }
    if (frames) memset(p,0,(size_t)frames*s->channels*sizeof(float));
}
NcAuStream *nc_au_device(int rate,int channels) {
    if (!nc_au_format(rate,channels)) return NULL;
    NcAuStream *s=calloc(1,sizeof *s);
    if (!s) return NULL;
    s->channels=channels;
    ma_device_config cfg=ma_device_config_init(ma_device_type_playback);
    cfg.playback.format=ma_format_f32;
    cfg.playback.channels=channels;
    cfg.sampleRate=rate;
    cfg.dataCallback=nc_au_callback;
    cfg.pUserData=s;
    if (ma_pcm_rb_init(ma_format_f32,channels,8192,NULL,NULL,&s->ring)==MA_SUCCESS) {
        if (ma_device_init(NULL,&cfg,&s->device)==MA_SUCCESS) {
            /* miniaudio can fall back to a silent timer. Only the test
             * profile has explicitly requested that backend. */
#ifndef LMX_TEST_AUDIO
            if (s->device.pContext->backend==ma_backend_null)
                ma_device_uninit(&s->device);
            else
#endif
                return s;
        }
        ma_pcm_rb_uninit(&s->ring);
    }
    free(s);
    return NULL;
}
int nc_au_alive(NcAuStream *s) {
    return s && (!s->started || ma_device_is_started(&s->device));
}
int nc_au_room(NcAuStream *s) {
    return s?(int)ma_pcm_rb_available_write(&s->ring):0;
}
int nc_au_pending(NcAuStream *s) {
    return s?(int)ma_pcm_rb_available_read(&s->ring):0;
}
int nc_au_push(NcAuStream *s,const float *input,int frames,double gain) {
    if (!nc_au_alive(s) || !input || frames<1 || frames>nc_au_room(s) || !isfinite(gain) || gain<0) return 0;
    while (frames) {
        ma_uint32 n=frames;
        void *ptr=NULL;
        if (ma_pcm_rb_acquire_write(&s->ring,&n,&ptr)!=MA_SUCCESS || !n) return 0;
        float *p=ptr;
        for (int i=0;i<(int)n*s->channels;i++) {
            double val=*input++*gain;
            if (!isfinite(val)) return 0;
            *p++=val>1?1.0f:val< -1?-1.0f:(float)val;
        }
        if (ma_pcm_rb_commit_write(&s->ring,n)!=MA_SUCCESS) return 0;
        frames-=(int)n;
    }
    if (!s->started) {
        if (ma_device_start(&s->device)!=MA_SUCCESS) return 0;
        s->started=1;
    }
    return 1;
}
void nc_au_stop(NcAuStream *s) {
    if (!s) return;
    ma_device_uninit(&s->device);
    ma_pcm_rb_uninit(&s->ring);
    free(s);
}
#else
NcAuStream *nc_au_device(int rate,int channels) { (void)rate; (void)channels; return NULL; }
int nc_au_alive(NcAuStream *s) { (void)s; return 0; }
int nc_au_room(NcAuStream *s) { (void)s; return 0; }
int nc_au_pending(NcAuStream *s) { (void)s; return 0; }
int nc_au_push(NcAuStream *s,const float *input,int frames,double gain) {
    (void)s; (void)input; (void)frames; (void)gain; return 0;
}
void nc_au_stop(NcAuStream *s) { (void)s; }
#endif
