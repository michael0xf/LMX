/* Node host helpers for code requiring native threads, devices or executable
 * pages. Only bounded values cross the WASM boundary, never host pointers. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "tinycthread/source/tinycthread.h"
#include "klib/kthread.h"
#include "kann/kann.h"
#include "sljit/sljit_src/sljitLir.h"
#include <SDL3/SDL.h>
#include <stdatomic.h>
#define MA_NO_SSE2
#define MA_NO_AVX2
#define MA_NO_NEON
#include "miniaudio/miniaudio.h"

static int square_thread(void *p) {
    int n = *(int *)p;
    return n*n;
}

int lmx_thread_square(int n) {
    int value = -1;
    thrd_t t;
    if (n < -46340 || n > 46340 || thrd_create(&t, square_thread, &n) != thrd_success) return -1;
    if (thrd_join(t, &value) != thrd_success) abort();
    return value;
}

static void square(void *p, long i, int tid) {
    (void)tid;
    ((double *)p)[i] *= ((double *)p)[i];
}

void lmx_parallel_squares(double *data, int count) {
    kt_for(2, square, data, count);
}

/* Compare the cost of the same batch using both KANN execution paths. */
int lmx_batch_cost(float *x, float *y, int count, float *out) {
    if (count < 2 || count > 4096) return -1;
    kann_t *a = kann_new(kann_layer_cost(kann_layer_input(1), 1, KANN_C_MSE), 0);
    if (!a) return -1;
    kann_set_batch_size(a, count);
    kann_feed_bind(a, KANN_F_IN, 0, &x);
    kann_feed_bind(a, KANN_F_TRUTH, 0, &y);
    out[0] = kann_cost(a, 0, 1);
    kann_mt(a, 2, count);
    if (!a->mt) { kann_delete(a); return -1; }
    out[1] = kann_cost(a, 0, 1);
    kann_delete(a);
    return 0;
}

/* Compile a two-argument integer operation using the host SLJIT engine.
 * The guest chooses an operation, never supplies machine code. */
int lmx_arithmetic(int op, int x, int y, int64_t *out) {
    sljit_s32 ops[] = { SLJIT_ADD, SLJIT_SUB, SLJIT_MUL };
    if (op < 0 || op > 2) return -1;
    struct sljit_compiler *c = sljit_create_compiler(NULL);
    if (!c) return -1;
    sljit_emit_enter(c, 0, SLJIT_ARGS2(W, W, W), 2, 2, 0);
    sljit_emit_op2(c, ops[op], SLJIT_R0, 0, SLJIT_S0, 0, SLJIT_S1, 0);
    sljit_emit_return(c, SLJIT_MOV, SLJIT_R0, 0);
    void *code = sljit_generate_code(c, 0, NULL);
    sljit_free_compiler(c);
    if (!code) return -1;
    typedef sljit_sw (SLJIT_FUNC *binary)(sljit_sw, sljit_sw);
    *out = ((binary)code)(x, y);
    sljit_free_code(code, NULL);
    return 0;
}

/* Use miniaudio for real audio. The compact SDL library has only disk and
 * dummy drivers. Exercise the SDL audio queue explicitly in headless CI. */
struct samples { const int16_t *pcm; unsigned count; atomic_uint used; };
static void play(ma_device *dev, void *output, const void *input, ma_uint32 frames) {
    (void)input;
    struct samples *stream = dev->pUserData;
    unsigned used = atomic_load(&stream->used);
    unsigned n = stream->count - used;
    if (n > frames) n = frames;
    memcpy(output, stream->pcm + used, n * sizeof(int16_t));
    memset((int16_t *)output + n, 0, (frames - n) * sizeof(int16_t));
    atomic_store(&stream->used, used+n);
}

static int playback(const int16_t *pcm, int count, int rate, int test) {
    struct samples stream = {pcm, (unsigned)count, 0};
    ma_device_config config = ma_device_config_init(ma_device_type_playback);
    config.playback.format = ma_format_s16;
    config.playback.channels = 1;
    config.sampleRate = rate;
    config.pUserData = &stream;
    config.dataCallback = play;
    ma_device dev;
    const ma_backend backends[] = {ma_backend_pulseaudio, ma_backend_alsa, ma_backend_jack};
    const ma_backend offline = ma_backend_null;
    if (ma_device_init_ex(test ? &offline : backends, test ? 1 : 3, NULL, &config, &dev) != MA_SUCCESS)
        return -2;
    int result = -3;
    if (ma_device_start(&dev) == MA_SUCCESS) {
        int timeout = 2000 + (int)((int64_t)count*1000/rate);
        while (atomic_load(&stream.used) < (unsigned)count && timeout > 0) {
            SDL_Delay(5);
            timeout -= 5;
        }
        if (atomic_load(&stream.used) == (unsigned)count) { SDL_Delay(100); result = count; }
    }
    ma_device_uninit(&dev);
    return result;
}

int lmx_play_pcm(const int16_t *pcm, int count, int rate) {
    if (!pcm || rate < 8000 || rate > 96000 || count < 1 || count > 30*rate) return -1;
    const char *driver = getenv("SDL_AUDIO_DRIVER");
    int test = driver && strcmp(driver, "dummy") == 0;
    int played = playback(pcm, count, rate, test);
    if (!test || played != count) return played;
    SDL_SetHint(SDL_HINT_AUDIO_DRIVER, "dummy");
    if (!SDL_InitSubSystem(SDL_INIT_AUDIO)) return -2;
    SDL_AudioSpec spec = {SDL_AUDIO_S16, 1, rate};
    SDL_AudioStream *s = SDL_OpenAudioDeviceStream(SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK,
                                                    &spec, NULL, NULL);
    int result = -3;
    if (s && SDL_PutAudioStreamData(s, pcm, count*2) && SDL_FlushAudioStream(s) &&
        SDL_ResumeAudioStreamDevice(s)) {
        Uint64 deadline = SDL_GetTicks() + 2000 + (Uint64)count * 1000 / rate;
        while (SDL_GetAudioStreamQueued(s) > 0 && SDL_GetTicks() < deadline) SDL_Delay(5);
        if (SDL_GetAudioStreamQueued(s) == 0) {
            SDL_Delay(100);
            result = count;
        }
    }
    if (s) SDL_DestroyAudioStream(s);
    SDL_QuitSubSystem(SDL_INIT_AUDIO);
    return result;
}

/* Actual RGBA software surface, independent of a window server. */
int lmx_surface(int color) {
    SDL_Surface *s = SDL_CreateSurface(16, 16, SDL_PIXELFORMAT_RGBA32);
    if (!s) return -1;
    Uint8 r,g,b,a;
    Uint32 pixel = SDL_MapSurfaceRGB(s, color >> 16, color >> 8, color);
    int ok = SDL_FillSurfaceRect(s, NULL, pixel) && SDL_ReadSurfacePixel(s, 5, 7, &r, &g, &b, &a);
    SDL_DestroySurface(s);
    return ok ? (r << 16) | (g << 8) | b : -1;
}
