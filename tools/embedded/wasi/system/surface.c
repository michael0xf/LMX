#include "SDL_internal.h"
#include <SDL3/SDL.h>
#include "cute_headers/cute_sound.h"
int surface(int color) {
    SDL_Surface *s = SDL_CreateSurface(16, 16, SDL_PIXELFORMAT_RGBA32);
    if (!s) return -1;
    Uint8 r,g,b,a;
    Uint32 pixel = SDL_MapSurfaceRGB(s, color >> 16, color >> 8, color);
    int ok = SDL_FillSurfaceRect(s, NULL, pixel) && SDL_ReadSurfacePixel(s, 5, 7, &r, &g, &b, &a);
    SDL_DestroySurface(s);
    return ok ? (r << 16) | (g << 8) | b : -1;
}
