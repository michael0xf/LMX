/* SDL3 private video driver. A single SDL window owns the real VBE/VGA
   display. The host is not involved in drawing or keyboard input. */
#include "SDL_internal.h"
#include "SDL_utils_c.h"
#include "video/SDL_sysvideo.h"
#include "events/SDL_keyboard_c.h"
#include "events/scancodes_windows.h" /* PC set-1 make codes */
#include <bios.h>
#include "video.h"

static SDL_KeyboardID keyboard;
static SDL_Window *active;
static SDL_Surface *frame;

static bool dos_init(SDL_VideoDevice *device)
{
    (void)device;
    if (!lmx_video_open(0, 0)) return SDL_SetError("No VGA or VBE display");
    SDL_DisplayMode mode = {0};
    mode.w = lmx_video_width();
    mode.h = lmx_video_height();
    mode.format = SDL_PIXELFORMAT_XRGB8888;
    if (!SDL_AddBasicVideoDisplay(&mode)) {
        lmx_video_close();
        return false;
    }
    keyboard = SDL_GetNextObjectID();
    SDL_AddKeyboard(keyboard, "BIOS keyboard");
    return true;
}

static void dos_quit(SDL_VideoDevice *device)
{
    (void)device;
    if (keyboard) SDL_RemoveKeyboard(keyboard);
    keyboard = 0;
    lmx_video_close();
}

static bool dos_window(SDL_VideoDevice *device, SDL_Window *window, SDL_PropertiesID props)
{
    (void)device;
    (void)props;
    if (active) return SDL_SetError("Only one physical DOS display is available");
    active = window;
    return true;
}

static void dos_destroy(SDL_VideoDevice *device, SDL_Window *window)
{
    (void)device;
    if (active == window) active = NULL;
}

static void dos_show(SDL_VideoDevice *device, SDL_Window *window)
{
    (void)device;
    SDL_SetKeyboardFocus(window);
}

static bool dos_frame(SDL_VideoDevice *device, SDL_Window *window,
                      SDL_PixelFormat *format, void **pixels, int *pitch)
{
    (void)device;
    int w, h;
    if (active != window || !SDL_GetWindowSizeInPixels(window, &w, &h)) return false;
    SDL_Surface *surface = SDL_CreateSurface(w, h, SDL_PIXELFORMAT_XRGB8888);
    if (!surface) return false;
    SDL_DestroySurface(frame);
    frame = surface;
    *format = surface->format;
    *pixels = surface->pixels;
    *pitch = surface->pitch;
    return true;
}

static void dos_free_frame(SDL_VideoDevice *device, SDL_Window *window)
{
    (void)device;
    if (window != active) return;
    SDL_DestroySurface(frame);
    frame = NULL;
}

static unsigned char index16(Uint32 rgb)
{
    unsigned r = (rgb >> 16) & 255, g = (rgb >> 8) & 255, b = rgb & 255;
    unsigned bright = (r > 210 || g > 210 || b > 210);
    unsigned cutoff = bright ? 160 : 116;
    unsigned index = 4 * (r >= cutoff) + 2 * (g >= cutoff) + (b >= cutoff);
    if (!index && r + g + b > 126) return 8;
    return index + 8 * bright;
}

static bool dos_update(SDL_VideoDevice *device, SDL_Window *window,
                       const SDL_Rect *rects, int count)
{
    (void)device;
    (void)rects;
    (void)count;
    if (!frame || active != window) return SDL_SetError("No active framebuffer");
    unsigned char *out = lmx_video_pixels();
    unsigned w = lmx_video_width(), h = lmx_video_height();
    if (!out || !w || !h) return SDL_SetError("Display closed");
    /* Fit the entire surface, preserving the original aspect ratio. */
    unsigned dw = w, dh = h;
    if (frame->w * h > frame->h * w) dh = SDL_max(1u, w * frame->h / frame->w);
    else dw = SDL_max(1u, h * frame->w / frame->h);
    SDL_memset(out, 0, w * h);
    out += ((h - dh) / 2) * w + (w - dw) / 2;
    for (unsigned y = 0; y < dh; ++y) {
        Uint32 *line = (Uint32 *)((Uint8 *)frame->pixels + (y * frame->h / dh) * frame->pitch);
        for (unsigned x = 0; x < dw; ++x) out[x] = index16(line[x * frame->w / dw]);
        out += w;
    }
    return lmx_video_present() || SDL_SetError("BIOS display transfer failed");
}

static void dos_pump(SDL_VideoDevice *device)
{
    (void)device;
    while (active && bioskey(_NKEYBRD_READY)) {
        unsigned key = bioskey(_NKEYBRD_READ);
        unsigned scan = (key >> 8) & 255, ascii = key & 255;
        if (scan >= 0x47 && scan <= 0x53 && (ascii == 0xe0 || !ascii)) scan |= 0x80;
        SDL_Scancode code = scan < SDL_arraysize(windows_scancode_table)
                            ? windows_scancode_table[scan] : SDL_SCANCODE_UNKNOWN;
        Uint64 now = SDL_GetTicksNS();
        /* BIOS gives completed keystrokes, not break interrupts. */
        if (code) SDL_SendKeyboardKey(now, keyboard, scan, code, true);
        if (ascii >= 32 && ascii < 127 && SDL_TextInputActive(active)) {
            char text[2] = {(char)ascii, 0};
            SDL_SendKeyboardText(text);
        }
        if (code) SDL_SendKeyboardKey(now, keyboard, scan, code, false);
    }
    sched_yield();
}

static void dos_free(SDL_VideoDevice *device) { SDL_free(device); }

static SDL_VideoDevice *dos_device(void)
{
    SDL_VideoDevice *device = SDL_calloc(1, sizeof *device);
    if (device) {
        device->VideoInit = dos_init;
        device->VideoQuit = dos_quit;
        device->PumpEvents = dos_pump;
        device->CreateSDLWindow = dos_window;
        device->DestroyWindow = dos_destroy;
        device->ShowWindow = dos_show;
        device->CreateWindowFramebuffer = dos_frame;
        device->UpdateWindowFramebuffer = dos_update;
        device->DestroyWindowFramebuffer = dos_free_frame;
        device->free = dos_free;
    }
    return device;
}

VideoBootStrap PRIVATE_bootstrap = {"freedos", "FreeDOS VBE/VGA", dos_device, NULL, true};
