/* WASI playback driver. The host pulls the actual SDL mixer one period at a
 * time and sends the resulting signed 16-bit stereo PCM to its own sink. */
#include "audio/SDL_sysaudio.h"
#include <wasi/api.h>

static SDL_AudioDevice *output;
static Uint8 *destination;
static int produced;

static bool OpenPlayback(SDL_AudioDevice *device)
{
    if (device->recording || output)
        return SDL_SetError("WASI supports a single playback device");
    device->spec.format = SDL_AUDIO_S16;
    device->spec.channels = 2;
    device->spec.freq = 48000;
    device->sample_frames = 512;
    output = device;
    return true;
}

static void ClosePlayback(SDL_AudioDevice *device)
{
    if (output == device)
        output = NULL;
}

static Uint8 *PlaybackBuffer(SDL_AudioDevice *device, int *size)
{
    if (device != output || !destination || *size != 2048)
        return NULL;
    return destination;
}

static bool Play(SDL_AudioDevice *device, const Uint8 *data, int size)
{
    if (device != output || data != destination)
        return SDL_SetError("Unexpected WASI playback buffer");
    produced = size;
    return true;
}

int lmx_sdl_render_pcm(void *pcm, int capacity)
{
    if (!output || destination || !pcm || capacity < 2048)
        return -1;
    destination = pcm;
    produced = 0;
    bool ok = SDL_PlaybackAudioThreadIterate(output);
    destination = NULL;
    return ok ? produced : -1;
}

static bool InitPlayback(SDL_AudioDriverImpl *impl)
{
    impl->OnlyHasDefaultPlaybackDevice = true;
    impl->ProvidesOwnCallbackThread = true;
    impl->OpenDevice = OpenPlayback;
    impl->CloseDevice = ClosePlayback;
    impl->GetDeviceBuf = PlaybackBuffer;
    impl->PlayDevice = Play;
    return true;
}

AudioBootStrap PRIVATEAUDIO_bootstrap = {
    "wasi", "WASI host PCM output", InitPlayback, false, false
};

char *SDL_SYS_GetExeName(void)
{
    size_t count, n;
    if (__wasi_args_sizes_get(&count, &n) || !count || !n)
        return NULL;
    char **args = SDL_calloc(count + 1, sizeof(char *));
    char *bytes = SDL_malloc(n), *result = NULL;
    if (args && bytes && !__wasi_args_get((uint8_t **)args, (uint8_t *)bytes)) {
        const char *slash = SDL_strrchr(args[0], '/');
        result = SDL_strdup(slash ? slash + 1 : args[0]);
    }
    SDL_free(bytes);
    SDL_free(args);
    return result;
}
