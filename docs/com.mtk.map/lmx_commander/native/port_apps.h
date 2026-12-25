#ifndef LMX_COMMANDER_PORT_APPS_H
#define LMX_COMMANDER_PORT_APPS_H

/* Linux device boundary. All policy (which entries to expose, what to play,
 * playback order, pause and seeking) belongs to tools_ui.lm2. */
#include <dirent.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <strings.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

static char *nc_apps_next(DIR *dir) {
    struct dirent *ent = readdir(dir);
    return ent ? ent->d_name : NULL;
}

static int nc_apps_regular(DIR *dir, const char *name) {
    struct stat st;
    return fstatat(dirfd(dir), name, &st, AT_SYMLINK_NOFOLLOW) == 0 && S_ISREG(st.st_mode);
}

/* Resolve a single directory entry again when opening it. Neither a replaced
 * symlink nor a FIFO can redirect or block the terminal. */
static int nc_apps_fd(DIR *dir, const char *name) {
    struct stat st;
    int fd = openat(dirfd(dir), name, O_RDONLY|O_NOFOLLOW|O_NONBLOCK|O_CLOEXEC);
    if (fd >= 0 && (fstat(fd, &st) != 0 || !S_ISREG(st.st_mode))) {
        close(fd);
        return -1;
    }
    return fd;
}

static char *nc_apps_read(DIR *dir, const char *name, size_t limit) {
    int fd = nc_apps_fd(dir, name);
    char *data = NULL;
    if (fd >= 0) {
        FILE *file = fdopen(fd, "rb");
        if (!file) { close(fd); return NULL; }
        data = malloc(limit + 1);
        if (data) {
            size_t n = fread(data, 1, limit + 1, file);
            if (n > limit || ferror(file) || memchr(data, 0, n)) {
                free(data);
                data = NULL;
            } else {
                data[n] = 0;
            }
        }
        fclose(file);
    }
    return data;
}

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

typedef struct NcAudio {
    ma_engine engine;
    ma_sound sound;
    int fd;
} NcAudio;

static void nc_audio_close(NcAudio *audio) {
    if (!audio) return;
    ma_sound_uninit(&audio->sound);
    ma_engine_uninit(&audio->engine);
    close(audio->fd);
    free(audio);
}

/* Give the streaming decoder a reference to the checked file. The descriptor
 * remains live until the device and its background reader have stopped. */
static NcAudio *nc_audio_play(DIR *dir, const char *name) {
    char path[64];
    NcAudio *audio = calloc(1, sizeof(*audio));
    if (!audio) return NULL;
    audio->fd = nc_apps_fd(dir, name);
    if (audio->fd < 0) { free(audio); return NULL; }
    snprintf(path, sizeof(path), "/proc/self/fd/%d", audio->fd);
    if (ma_engine_init(NULL, &audio->engine) == MA_SUCCESS) {
        if (ma_sound_init_from_file(&audio->engine, path, MA_SOUND_FLAG_STREAM | MA_SOUND_FLAG_NO_SPATIALIZATION,
                                    NULL, NULL, &audio->sound) == MA_SUCCESS) {
            if (ma_sound_start(&audio->sound) == MA_SUCCESS) return audio;
            ma_sound_uninit(&audio->sound);
        }
        ma_engine_uninit(&audio->engine);
    }
    close(audio->fd);
    free(audio);
    return NULL;
}

static int nc_audio_done(NcAudio *a) { return ma_sound_at_end(&a->sound); }

static int nc_audio_pause(NcAudio *a, int pause) {
    return pause ? ma_sound_stop(&a->sound) : ma_sound_start(&a->sound);
}

static int nc_audio_time(NcAudio *a, int length) {
    float t = 0;
    ma_result rc = length ? ma_sound_get_length_in_seconds(&a->sound, &t)
                          : ma_sound_get_cursor_in_seconds(&a->sound, &t);
    if (rc != MA_SUCCESS || !(t >= 0 && t < 2147483.0f)) return 0;
    return (int)(t * 1000.0f + 0.5f);
}

static int nc_audio_seek(NcAudio *a, int ms) { return ma_sound_seek_to_second(&a->sound, (float)ms / 1000.0f); }
#endif
