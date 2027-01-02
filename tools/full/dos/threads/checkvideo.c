/* Exercise the real driver. A software surface alone would not detect
   broken hardware initialization, colour conversion or BIOS key handling. */
#include <SDL3/SDL.h>
#include <dpmi.h>
#include <stdio.h>
#include <string.h>
#include "video.h"

#define CHECK(x) do { if (!(x)) { \
    printf("FAIL %d %s (%s)\n", __LINE__, #x, SDL_GetError()); \
    SDL_Quit(); return 1; \
} } while (0)

static volatile int triggered;
static Uint32 callback(void *data, SDL_TimerID timer, Uint32 ms)
{
    (void)data;
    (void)timer;
    (void)ms;
    triggered = 1;
    return 0;
}

int main(void)
{
    CHECK(SDL_GetVersion() >= 3000000);
    CHECK(!strcmp(SDL_GetPlatform(), "FreeDOS"));
    CHECK(SDL_Init(SDL_INIT_VIDEO));
    CHECK(!strcmp(SDL_GetCurrentVideoDriver(), "freedos"));
    SDL_Window *window = SDL_CreateWindow("DOS", 160, 120, 0);
    CHECK(window);
    SDL_Surface *surface = SDL_GetWindowSurface(window);
    CHECK(surface);
    CHECK(SDL_FillSurfaceRect(surface, NULL, SDL_MapSurfaceRGB(surface, 255, 0, 0)));
    CHECK(SDL_UpdateWindowSurface(window));
    unsigned width = lmx_video_width(), height = lmx_video_height();
    CHECK(width >= 640 && height >= 480);
    CHECK(lmx_video_pixels()[width * (height / 2) + width / 2] == 12);

    /* Put an A key into the real BIOS queue, not SDL_PushEvent. */
    __dpmi_regs r = {0};
    r.h.ah = 5;
    r.x.cx = 0x1e61;
    CHECK(!__dpmi_int(0x16, &r) && !r.h.al);
    SDL_Event ev;
    int down = 0, up = 0;
    while (SDL_PollEvent(&ev)) {
        if (ev.type == SDL_EVENT_KEY_DOWN && ev.key.scancode == SDL_SCANCODE_A) ++down;
        if (ev.type == SDL_EVENT_KEY_UP && ev.key.scancode == SDL_SCANCODE_A) ++up;
    }
    CHECK(down == 1 && up == 1);

    Uint64 start = SDL_GetTicks();
    CHECK(SDL_AddTimer(10, callback, NULL));
    SDL_Delay(100);
    CHECK(SDL_GetTicks() - start >= 100 && triggered);
    SDL_DestroyWindow(window);
    SDL_Quit();
    printf("PASS SDL3 %ux%u display keyboard and timer\n", width, height);
    return 0;
}
