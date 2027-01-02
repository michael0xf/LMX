#ifndef NC_WASI_PORT_APPS
#define NC_WASI_PORT_APPS
/* Preserve the common desktop catalogue and miniaudio codec implementation.
 * Only the playback device is outside the single-threaded guest. */
#include_next <port_apps.h>

#if defined(__wasi__) && defined(NC_GUI) && defined(NC_AUDIO)
#include <audio_edit/port_audio_edit_api.h>
#include <math.h>
#include <stdint.h>

#define NC_PCM(name) __attribute__((import_module("commander_gui"),import_name(#name)))
NC_PCM(pcm_open) extern int nc_pcm_open(int rate, int channels, int capacity);
NC_PCM(pcm_pending) extern int nc_pcm_pending(int stream);
NC_PCM(pcm_push) extern int nc_pcm_push(int stream, const float *samples, int frames);
NC_PCM(pcm_close) extern void nc_pcm_close(int stream);

typedef struct { int id, rate, channels, capacity; } NcNodeStream;
static int nc_node_open(NcNodeStream *s, int rate, int channels, int capacity) {
    if (rate < 1 || rate > 768000 || (channels != 1 && channels != 2)) return MA_INVALID_ARGS;
    *s = (NcNodeStream){nc_pcm_open(rate, channels, capacity), rate, channels, capacity};
    return s->id > 0 ? MA_SUCCESS : MA_NO_DEVICE;
}
static void nc_node_close(NcNodeStream *s) {
    if (s && s->id > 0) nc_pcm_close(s->id);
    if (s) s->id = 0;
}
static int nc_node_pending(NcNodeStream *s) {
    return s && s->id > 0 ? nc_pcm_pending(s->id) : -1;
}
static int nc_node_room(NcNodeStream *s) {
    int n = nc_node_pending(s);
    return n < 0 || n > s->capacity ? 0 : s->capacity - n;
}

/* The editor supplies complete mono or stereo float frames at its document
 * rate. Preserve gain, clipping and the 8192-frame backpressure contract. */
static NcNodeStream *nc_editor_open(int rate, int channels) {
    NcNodeStream *s = malloc(sizeof(*s));
    if (s && nc_node_open(s, rate, channels, 8192) == MA_SUCCESS) return s;
    free(s);
    return NULL;
}
static int nc_editor_write(NcNodeStream *s, const float *src, int frames, double gain) {
    if (!s || !src || frames < 1 || frames > nc_node_room(s) || !isfinite(gain) || gain < 0) return 0;
    float block[8192 * 2];
    for (int i=0; i<frames*s->channels; ++i) {
        double v = src[i]*gain;
        if (!isfinite(v)) return 0;
        block[i] = v > 1 ? 1 : v < -1 ? -1 : (float)v;
    }
    return nc_pcm_push(s->id, block, frames);
}
static void nc_editor_stop(NcNodeStream *s) { nc_node_close(s); free(s); }

/* Streaming player. The checked guest descriptor stays pinned until L2
 * closes it. No host pathname, shell command or guest fd crosses the bridge. */
typedef struct {
    ma_decoder decoder;
    NcNodeStream *sink;
    int fd, playing, eof;
    off_t offset;
    ma_uint64 sent, length;
} NcNodeSound;
static ma_result nc_music_read(ma_decoder *d, void *out, size_t n, size_t *got) {
    NcNodeSound *s = d->pUserData;
    ssize_t rc;
    do rc = pread(s->fd, out, n, s->offset); while (rc < 0 && errno == EINTR);
    *got = rc > 0 ? (size_t)rc : 0;
    s->offset += *got;
    return rc < 0 ? MA_IO_ERROR : rc ? MA_SUCCESS : MA_AT_END;
}
static ma_result nc_music_seek(ma_decoder *d, ma_int64 delta, ma_seek_origin origin) {
    NcNodeSound *s = d->pUserData;
    off_t base = origin == ma_seek_origin_current ? s->offset : 0;
    if (origin == ma_seek_origin_end) {
        struct stat st;
        if (fstat(s->fd, &st)) return MA_IO_ERROR;
        base = st.st_size;
    }
    if (delta > INT64_MAX - base || delta < -base) return MA_BAD_SEEK;
    s->offset = base + delta;
    return MA_SUCCESS;
}
static int nc_music_open(NcNodeStream *engine, int fd, NcNodeSound *s) {
    s->fd = fd;
    s->sink = engine;
    ma_decoder_config config = ma_decoder_config_init(ma_format_f32, engine->channels, engine->rate);
    ma_result result = ma_decoder_init(nc_music_read, nc_music_seek, s, &config, &s->decoder);
    if (result == MA_SUCCESS) ma_decoder_get_length_in_pcm_frames(&s->decoder, &s->length);
    return result;
}
static ma_uint64 nc_music_position(NcNodeSound *s) {
    int buffered = nc_node_pending(s->sink);
    return buffered > 0 && (ma_uint64)buffered <= s->sent ? s->sent - buffered : s->sent;
}
static int nc_music_fill(NcNodeSound *s) {
    if (!s->playing || s->eof) return MA_SUCCESS;
    int room = nc_node_room(s->sink);
    if (room == 0 && nc_node_pending(s->sink) < 0) return MA_IO_ERROR;
    while (room > 0) {
        float samples[4096*2];
        ma_uint64 count = 0;
        ma_result r = ma_decoder_read_pcm_frames(&s->decoder, samples, room > 4096 ? 4096 : room, &count);
        if (r != MA_SUCCESS && r != MA_AT_END) return r;
        if (count && !nc_pcm_push(s->sink->id, samples, (int)count)) return MA_IO_ERROR;
        s->sent += count;
        room -= (int)count;
        if (!count || r == MA_AT_END) { s->eof = 1; break; }
    }
    return MA_SUCCESS;
}
static int nc_music_start(NcNodeSound *s) {
    NcNodeStream *sink = s->sink;
    if (!sink->id && nc_node_open(sink, sink->rate, sink->channels, sink->capacity) != MA_SUCCESS)
        return MA_NO_DEVICE;
    s->playing = 1;
    return nc_music_fill(s);
}
static int nc_music_end(NcNodeSound *s) {
    return nc_music_fill(s) != MA_SUCCESS || (s->eof && nc_node_pending(s->sink) <= 0);
}
static int nc_music_move(NcNodeSound *s, ma_uint64 where, int resume) {
    ma_result r = ma_decoder_seek_to_pcm_frame(&s->decoder, where);
    if (r != MA_SUCCESS) return r;
    nc_node_close(s->sink);
    s->sent = where;
    s->eof = s->playing = 0;
    return resume ? nc_music_start(s) : MA_SUCCESS;
}
static int nc_music_pause(NcNodeSound *s) { return nc_music_move(s, nc_music_position(s), 0); }
static int nc_music_jump(NcNodeSound *s, float t) {
    if (!isfinite(t) || t < 0 || t > 2147483) return MA_INVALID_ARGS;
    return nc_music_move(s, (ma_uint64)(t*s->sink->rate), s->playing);
}
static int nc_music_time(NcNodeSound *s, float *seconds, int length) {
    if (!length && nc_music_fill(s) != MA_SUCCESS) return MA_IO_ERROR;
    *seconds = (float)(length ? s->length : nc_music_position(s)) / s->sink->rate;
    return MA_SUCCESS;
}
static void nc_music_close(NcNodeSound *s) { ma_decoder_uninit(&s->decoder); }

/* These are the device calls emitted by audio/enabled.lm2 and audio_file.lm2.
 * The original player owns track selection, transitions and transport control. */
#define nc_au_device nc_editor_open
#define nc_au_alive(s) (nc_node_pending(s) >= 0)
#define nc_au_pending nc_node_pending
#define nc_au_room nc_node_room
#define nc_au_push nc_editor_write
#define nc_au_stop nc_editor_stop
#define ma_engine NcNodeStream
#define ma_sound NcNodeSound
#define NcAudio NcNodeSound
#define ma_engine_init(config,s) nc_node_open(s,48000,2,24000)
#define ma_engine_uninit nc_node_close
#define nc_audio_open(engine,fd,flags,sound) nc_music_open(engine,fd,sound)
#undef nc_audio_close
#define nc_audio_close nc_music_close
#define ma_sound_start nc_music_start
#define ma_sound_stop nc_music_pause
#define ma_sound_at_end nc_music_end
#define ma_sound_seek_to_second nc_music_jump
#define ma_sound_get_cursor_in_seconds(s,t) nc_music_time(s,t,0)
#define ma_sound_get_length_in_seconds(s,t) nc_music_time(s,t,1)
#endif
#endif
