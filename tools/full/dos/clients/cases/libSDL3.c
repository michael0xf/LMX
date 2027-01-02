#include "common.h"
#include "SDL3/SDL.h"

int main(void)
{
    SDL_Surface *s = SDL_CreateSurface(16, 16, SDL_PIXELFORMAT_RGBA32);
    CHECK(s);
    Uint8 r, g, b, a;
    Uint32 color = SDL_MapSurfaceRGB(s, 0x54, 0xac, 0xf0);
    CHECK(SDL_FillSurfaceRect(s, NULL, color) && SDL_ReadSurfacePixel(s, 5, 7, &r, &g, &b, &a));
    printf("%02x%02x%02x", r, g, b);
    SDL_DestroySurface(s);
    return 0;
}
