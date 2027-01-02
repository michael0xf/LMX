/* Run against the real WASI SDL implementation with a controlled display. */
#define SDL_MAIN_HANDLED
#include <SDL3/SDL.h>
#include <SDL3/SDL_main.h>
#include <stdio.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "%s: %s\n", #x, SDL_GetError()); return 1; } } while (0)

int main(void)
{
    SDL_SetMainReady();
    CHECK(SDL_Init(SDL_INIT_VIDEO));
    SDL_Window *window = SDL_CreateWindow("LMX Commander", 720, 480, SDL_WINDOW_RESIZABLE);
    CHECK(window);
    CHECK(SDL_HasKeyboard());
    CHECK(SDL_StartTextInput(window));
    SDL_Surface *s = SDL_GetWindowSurface(window);
    CHECK(s && s->w == 720 && s->h == 480);
    Uint32 rgb = SDL_MapSurfaceRGB(s, 10, 20, 30);
    CHECK(SDL_FillSurfaceRect(s, NULL, rgb));
    CHECK(SDL_UpdateWindowSurface(window));
    CHECK(SDL_SetClipboardText("Копия"));
    char *text = SDL_GetClipboardText();
    CHECK(text && SDL_strcmp(text, "Вставка") == 0);
    SDL_free(text);
    int mask = 0;
    for (int i=0; i<100; ++i) {
        SDL_Event e;
        if (!SDL_WaitEventTimeout(&e, 80)) break;
        if (e.type == SDL_EVENT_TEXT_INPUT && !SDL_strcmp(e.text.text, "ж")) mask |= 1;
        if (e.type == SDL_EVENT_KEY_DOWN && e.key.key == SDLK_F3) mask |= 2;
        if (e.type == SDL_EVENT_MOUSE_BUTTON_DOWN && e.button.x == 31 && e.button.y == 42) mask |= 4;
        if (e.type == SDL_EVENT_MOUSE_WHEEL && e.wheel.y < 0) mask |= 8;
        if (e.type == SDL_EVENT_WINDOW_RESIZED && e.window.data1 == 800) mask |= 16;
        if (e.type == SDL_EVENT_WINDOW_CLOSE_REQUESTED) { mask |= 32; break; }
    }
    if (mask != 63) fprintf(stderr, "events = %d\n", mask);
    CHECK(mask == 63);
    s = SDL_GetWindowSurface(window);
    CHECK(s && s->w == 800 && s->h == 600);
    SDL_DestroyWindow(window);
    SDL_Quit();
    return 0;
}
