#ifndef LMX_COMMANDER_PORT_APPS_H
#define LMX_COMMANDER_PORT_APPS_H
#if defined(NC_NO_AUDIO) || defined(NC_GUI)
#define NC_EXTERNAL_PLAYER 0
#else
#define NC_EXTERNAL_PLAYER 1
#endif
#if defined(NC_AUDIO) || defined(LMX_TEST_AUDIO)

/* Reopen only the descriptor pinned and checked in L2. */
#if defined(__APPLE__)
#define nc_audio_descriptor "/dev/fd/%d"
#else
#define nc_audio_descriptor "/proc/self/fd/%d"
#endif

/* Build miniaudio once with just the enabled codecs and backends.
 * Device lifetime and all filesystem access are in audio/enabled.lm2. */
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
#define MINIAUDIO_IMPLEMENTATION
#include <miniaudio.h>
#if defined(_WIN32)
#include <port_audio.h>
#else
typedef ma_sound NcAudio;
static ma_result nc_audio_open(ma_engine *engine, int fd, int flags, ma_sound *sound) {
    char path[64];
    snprintf(path, sizeof(path), nc_audio_descriptor, fd);
    return ma_sound_init_from_file(engine,path,flags,NULL,NULL,sound);
}
#define nc_audio_close ma_sound_uninit
#endif
#endif
#endif
