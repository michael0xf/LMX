#ifndef LMX_COMMANDER_PORT_APPS_H
#define LMX_COMMANDER_PORT_APPS_H

/* Reopen only the descriptor pinned and checked in L2. */
#if defined(__APPLE__)
#define nc_audio_descriptor "/dev/fd/%d"
#else
#define nc_audio_descriptor "/proc/self/fd/%d"
#endif

/* Build miniaudio once with just the enabled codecs and backends.
 * Device lifetime and all filesystem access are in tools_ui.lm2. */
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
#endif
