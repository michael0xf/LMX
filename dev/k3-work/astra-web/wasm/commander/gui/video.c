/* SDL3 video driver for Commander's single WASI window. SDL still owns the
 * surfaces, event queue, keymap, mouse gestures and text input state. */
#include "SDL_internal.h"
#include "video/SDL_sysvideo.h"
#include "video/SDL_clipboard_c.h"
#include "video/dummy/SDL_nullframebuffer_c.h"
#include "events/SDL_events_c.h"
#include "events/SDL_keysym_to_scancode_c.h"
#include "events/SDL_keysym_to_keycode_c.h"

#define NODE(name) __attribute__((import_module("commander_gui"),import_name(#name)))
NODE(screen) extern int nc_video_host_screen(int *dimensions);
NODE(open) extern int nc_video_host_open(const char *title, int w, int h);
NODE(close) extern void nc_video_host_close(void);
NODE(resize) extern void nc_video_host_resize(int w, int h);
NODE(cursor) extern void nc_video_host_cursor(int shape);
NODE(capture) extern int nc_video_host_capture(int on);
NODE(present) extern int nc_video_host_present(const void *pixels, int w, int h, int pitch);
NODE(poll) extern int nc_video_host_poll(int *data, int wait_ms);
NODE(copy) extern int nc_video_host_copy(int png, const void *data, int length);
NODE(paste) extern int nc_video_host_paste(char *data, int capacity);

static SDL_Window *view;

static SDL_Cursor *make_cursor(SDL_SystemCursor shape)
{
    SDL_Cursor *c = SDL_calloc(1, sizeof(*c) + sizeof(shape));
    if (c) {
        c->internal = (SDL_CursorData *)(c+1);
        SDL_memcpy(c->internal, &shape, sizeof(shape));
    }
    return c;
}
static bool show_cursor(SDL_Cursor *cursor)
{
    SDL_SystemCursor shape = SDL_SYSTEM_CURSOR_DEFAULT;
    if (cursor) SDL_memcpy(&shape, cursor->internal, sizeof(shape));
    nc_video_host_cursor(cursor ? (int)shape : -1);
    return true;
}
static void free_cursor(SDL_Cursor *cursor) { SDL_free(cursor); }
static bool capture(SDL_Window *window) { return nc_video_host_capture(window != NULL); }

static bool init(SDL_VideoDevice *device)
{
    int screen[3];
    if (!nc_video_host_screen(screen)) return SDL_SetError("Unable to connect to the Node display");
    SDL_DisplayMode mode = { .format = SDL_PIXELFORMAT_XRGB8888, .w = screen[0], .h = screen[1] };
    SDL_DisplayID id = SDL_AddBasicVideoDisplay(&mode);
    if (!id) return false;
    SDL_GetVideoDisplay(id)->content_scale = screen[2] / 1000.0f;
    SDL_Mouse *mouse = SDL_GetMouse();
    mouse->CreateSystemCursor = make_cursor;
    mouse->ShowCursor = show_cursor;
    mouse->FreeCursor = free_cursor;
    mouse->CaptureMouse = capture;
    SDL_SetDefaultCursor(make_cursor(SDL_SYSTEM_CURSOR_DEFAULT));
    SDL_AddMouse(1, "Node pointer");
    SDL_AddKeyboard(1, "Node keyboard");
    return true;
}

static bool create_window(SDL_VideoDevice *device, SDL_Window *window, SDL_PropertiesID properties)
{
    if (view) return SDL_SetError("Commander already has a window");
    const char *title = SDL_GetStringProperty(properties, SDL_PROP_WINDOW_CREATE_TITLE_STRING, "LMX Commander");
    if (!nc_video_host_open(title, window->w, window->h)) return SDL_SetError("Node window creation failed");
    view = window;
    return true;
}
static void show_window(SDL_VideoDevice *device, SDL_Window *window)
{
    SDL_SetKeyboardFocus(window);
    SDL_SetMouseFocus(window);
}
static void destroy_window(SDL_VideoDevice *device, SDL_Window *window)
{
    if (window == view) view = NULL;
}
static void quit(SDL_VideoDevice *device) { nc_video_host_close(); }
static void resize(SDL_VideoDevice *device, SDL_Window *window)
{
    nc_video_host_resize(window->pending.w, window->pending.h);
    SDL_SendWindowEvent(window, SDL_EVENT_WINDOW_RESIZED, window->pending.w, window->pending.h);
}
static bool present(SDL_VideoDevice *device, SDL_Window *window, const SDL_Rect *rects, int count)
{
    SDL_Surface *s = window->surface;
    return (s && nc_video_host_present(s->pixels, s->w, s->h, s->pitch)) || SDL_SetError("Node framebuffer unavailable");
}

static bool copy(SDL_VideoDevice *device)
{
    if (!device->clipboard_callback) return nc_video_host_copy(0, NULL, 0);
    for (size_t i = 0; i < device->num_clipboard_mime_types; ++i) {
        const char *type = device->clipboard_mime_types[i];
        bool png = SDL_strcmp(type, "image/png") == 0;
        if (!png && !SDL_IsTextMimeType(type)) continue;
        size_t n;
        const void *data = device->clipboard_callback(device->clipboard_userdata, type, &n);
        if (data && n <= SDL_MAX_SINT32) return nc_video_host_copy(png, data, (int)n);
    }
    return SDL_SetError("Unsupported clipboard format");
}
static char *paste(SDL_VideoDevice *device)
{
    int n = nc_video_host_paste(NULL, 0);
    if (n < 0) return NULL;
    char *text = SDL_malloc((size_t)n + 1);
    if (!text) return NULL;
    if (nc_video_host_paste(text, n) != n) { SDL_free(text); return NULL; }
    text[n] = 0;
    return text;
}

static SDL_Keymod modifiers(int bits)
{
    return ((bits & 1) ? SDL_KMOD_LSHIFT : 0) | ((bits & 2) ? SDL_KMOD_CAPS : 0) |
           ((bits & 4) ? SDL_KMOD_LCTRL : 0) | ((bits & 8) ? SDL_KMOD_LALT : 0) |
           ((bits & 16) ? SDL_KMOD_NUM : 0) | ((bits & 64) ? SDL_KMOD_LGUI : 0) |
           ((bits & 128) ? SDL_KMOD_MODE : 0);
}

/* poll writes six i32s. The first two hold a keysym and raw keycode, or
 * logical X/Y. SDL translates the physical key separately from typed text. */
static int next_event(int wait_ms)
{
    int p[6];
    if (!view) return 0;
    int kind = nc_video_host_poll(p, wait_ms);
    if (!kind) return 0;
    Uint64 time = SDL_GetTicksNS();
    if (kind >= 1 && kind <= 6) SDL_SetModState(modifiers(p[3]));
    switch (kind) {
    case 1: case 2: {
        SDL_Scancode scan = SDL_GetScancodeFromKeySym(p[0], p[1]);
        SDL_SendKeyboardKey(time, 1, p[1], scan, kind == 1);
        if (kind == 1 && SDL_TextInputActive(view) && !(p[3] & (4 | 8 | 64))) {
            Uint32 ch = p[4] ? (Uint32)p[4] : SDL_GetKeyCodeFromKeySym(p[2], p[1], SDL_GetModState());
            if (ch >= 32 && ch != 127 && ch <= 0x10ffff) {
                char text[5];
                *SDL_UCS4ToUTF8(ch, text) = 0;
                SDL_SendKeyboardText(text);
            }
        }
        break;
    }
    case 3: case 4: case 5: case 6:
        SDL_SendMouseMotion(time, view, 1, false, p[0], p[1]);
        if (kind == 4 || kind == 5) SDL_SendMouseButton(time, view, 1, p[2], kind == 4);
        if (kind == 6) SDL_SendMouseWheel(time, view, 1, p[4], p[2], SDL_MOUSEWHEEL_NORMAL);
        break;
    case 7: SDL_SendWindowEvent(view, SDL_EVENT_WINDOW_RESIZED, p[0], p[1]); break;
    case 8: SDL_SetKeyboardFocus(view); break;
    case 9: SDL_SetKeyboardFocus(NULL); break;
    case 10: SDL_SetMouseFocus(NULL); break;
    case 11: SDL_SendWindowEvent(view, SDL_EVENT_WINDOW_EXPOSED, 0, 0); break;
    case 12: SDL_SendWindowEvent(view, SDL_EVENT_WINDOW_CLOSE_REQUESTED, 0, 0); break;
    }
    return 1;
}

static void pump(SDL_VideoDevice *device)
{
    for (int i = 0; i < 64 && next_event(0); ++i) {}
}
static int wait_event(SDL_VideoDevice *device, Sint64 ns)
{
    return next_event(ns < 0 ? -1 : (int)SDL_min(SDL_NS_TO_MS(ns) + 1, SDL_MAX_SINT32));
}
static void wake(SDL_VideoDevice *device, SDL_Window *window)
{
    /* WASI has one guest thread. Node wakes nc_video_host_poll on each queued event. */
}
static void destroy(SDL_VideoDevice *device) { SDL_free(device); }

static SDL_VideoDevice *create(void)
{
    SDL_VideoDevice *d = SDL_calloc(1, sizeof(*d));
    if (!d) return NULL;
    d->VideoInit = init;
    d->VideoQuit = quit;
    d->CreateSDLWindow = create_window;
    d->DestroyWindow = destroy_window;
    d->ShowWindow = show_window;
    d->SetWindowSize = resize;
    d->CreateWindowFramebuffer = SDL_DUMMY_CreateWindowFramebuffer;
    d->UpdateWindowFramebuffer = present;
    d->DestroyWindowFramebuffer = SDL_DUMMY_DestroyWindowFramebuffer;
    d->PumpEvents = pump;
    d->WaitEventTimeout = wait_event;
    d->SendWakeupEvent = wake;
    d->SetClipboardData = copy;
    d->GetClipboardText = paste;
    d->free = destroy;
    return d;
}

VideoBootStrap PRIVATE_bootstrap = { "node", "Node software window", create, NULL, false };
