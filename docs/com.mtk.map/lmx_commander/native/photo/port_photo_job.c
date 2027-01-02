#include "port_photo_job.h"
#include <stdlib.h>
#include "../gui/image.h"

#ifdef _WIN32
#include <windows.h>
typedef LONG PhotoFlag;
static int photo_read(PhotoFlag *p) { return (int)InterlockedCompareExchange(p, 0, 0); }
static int photo_post(PhotoFlag *p, int v) { return (int)InterlockedExchange(p, v); }
#else
#include <pthread.h>
typedef unsigned PhotoFlag;
#ifdef __TINYC__
/* The same acquire / acquire-release libatomic ABI as the LMX runtime. */
unsigned __atomic_load_4(void *, int);
unsigned __atomic_exchange_4(void *, unsigned, int);
static int photo_read(PhotoFlag *p) { return (int)__atomic_load_4(p, 2); }
static int photo_post(PhotoFlag *p, int v) { return (int)__atomic_exchange_4(p, (unsigned)v, 4); }
#else
static int photo_read(PhotoFlag *p) { return (int)__atomic_load_n(p, __ATOMIC_ACQUIRE); }
static int photo_post(PhotoFlag *p, int v) {
    return (int)__atomic_exchange_n(p, (unsigned)v, __ATOMIC_ACQ_REL);
}
#endif
#endif

enum { PHOTO_RUNNING, PHOTO_READY, PHOTO_CANCELLED };

struct NcPhotoJob {
    unsigned char *input;
    int bytes, edge, format;
    NcPhoto *result;
    int deferred, inspect;
    NcPhotoStats stats;
    PhotoFlag state;
};

/* The UI is the sole sender. An abandoned conversion can still be using
 * the resizer's static test hook. Schedule the next photo on a later UI
 * tick in that case. Only TinyCC's terminal also shares state with QR/PDF. */
static PhotoFlag photo_pending;
int nc_ph_inflight(void) {
#if defined(__TINYC__) && defined(NC_IMAGE_TERMINAL)
    return photo_read(&photo_pending);
#else
    return 0;
#endif
}

static void photo_discard(NcPhotoJob *job) {
    if (job->result) nc_photo_free(job->result);
    free(job);
}

static void photo_measure(NcPhotoJob *job) {
    unsigned *pixels = NULL;
    int w, h;
    if (!nc_image_decode(job->input, job->bytes, &pixels, &w, &h)) return;
    NcPhotoStats *s = &job->stats;
    unsigned long long r = 0, g = 0, b = 0;
    /* The raster limit bounds w*h, but each sum can exceed 32 bits. */
    for (int i = 0; i < w*h; ++i) {
        if (!(i & 65535) && photo_read(&job->state) == PHOTO_CANCELLED) {
            nc_image_free(pixels);
            return;
        }
        unsigned p = pixels[i], alpha = p >> 24;
        if (!alpha) { ++s->clear; continue; }
        if (alpha == 255) ++s->opaque;
        else ++s->partial;
        r += (p >> 16) & 255;
        g += (p >> 8) & 255;
        b += p & 255;
    }
    nc_image_free(pixels);
    s->w = w;
    s->h = h;
    int n = s->partial + s->opaque;
    if (n) {
        s->red = (int)((r + n/2) / n);
        s->green = (int)((g + n/2) / n);
        s->blue = (int)((b + n/2) / n);
    }
}

static void photo_run(NcPhotoJob *job) {
    if (photo_read(&job->state) == PHOTO_RUNNING) {
        if (job->inspect) photo_measure(job);
        else job->result = nc_photo_convert(job->input, job->bytes, job->edge, job->format);
    }
    free(job->input);
    photo_post(&photo_pending, 0);
    /* Whichever post happens second owns cleanup. After publishing READY
     * the worker must never touch a job still owned by the receiver. */
    if (photo_post(&job->state, PHOTO_READY) == PHOTO_CANCELLED)
        photo_discard(job);
}

#if defined(__wasi__)
static int photo_launch(NcPhotoJob *job) {
    photo_run(job);
    return 1;
}
#elif defined(_WIN32)
static DWORD WINAPI photo_worker(void *message) {
    photo_run((NcPhotoJob *)message);
    return 0;
}
static int photo_launch(NcPhotoJob *job) {
    HANDLE thread = CreateThread(NULL, 0, photo_worker, job, 0, NULL);
    if (!thread) return 0;
    CloseHandle(thread);
    return 1;
}
#else
static void *photo_worker(void *message) {
    photo_run((NcPhotoJob *)message);
    return NULL;
}
static int photo_launch(NcPhotoJob *job) {
    pthread_t thread;
    pthread_attr_t attr;
    if (pthread_attr_init(&attr)) return 0;
    int ok = !pthread_attr_setdetachstate(&attr, PTHREAD_CREATE_DETACHED) &&
             !pthread_create(&thread, &attr, photo_worker, job);
    pthread_attr_destroy(&attr);
    return ok;
}
#endif

static int photo_submit(NcPhotoJob *job) {
    if (photo_read(&photo_pending)) {
        job->deferred = 1;
        return 1;
    }
    job->deferred = 0;
    photo_post(&photo_pending, 1);
    if (photo_launch(job)) return 1;
    photo_post(&photo_pending, 0);
    return 0;
}

static NcPhotoJob *photo_start(unsigned char *input, int bytes, int edge, int format, int inspect) {
    if (!input || bytes <= 0) {
        free(input);
        return NULL;
    }
    NcPhotoJob *job = (NcPhotoJob *)calloc(1, sizeof *job);
    if (job) {
        job->inspect = inspect;
        job->input = input;
        job->bytes = bytes;
        job->edge = edge;
        job->format = format;
        if (photo_submit(job)) return job;
        free(job);
    }
    free(input);
    return NULL;
}

NcPhotoJob *nc_ph_start(unsigned char *input, int bytes, int edge, int format) {
    return photo_start(input, bytes, edge, format, 0);
}

NcPhotoJob *nc_ph_inspect(unsigned char *input, int bytes) {
    return photo_start(input, bytes, 0, 0, 1);
}

NcPhotoStats *nc_ph_stats(NcPhotoJob *job) {
    if (!nc_ph_ready(job) || !job->stats.w) return NULL;
    return &job->stats;
}

int nc_ph_ready(NcPhotoJob *job) {
    if (!job) return 0;
    if (job->deferred && !photo_submit(job)) {
        /* The original start already returned. Report a failed conversion. */
        free(job->input);
        photo_post(&job->state, PHOTO_READY);
    }
    return photo_read(&job->state) == PHOTO_READY;
}

NcPhoto *nc_ph_take(NcPhotoJob *job) {
    if (!nc_ph_ready(job)) return NULL;
    NcPhoto *result = job->result;
    free(job);
    return result;
}

void nc_ph_cancel(NcPhotoJob *job) {
    if (!job) return;
    if (job->deferred) {
        free(job->input);
        free(job);
    } else if (photo_post(&job->state, PHOTO_CANCELLED) == PHOTO_READY) {
        photo_discard(job);
    }
}
