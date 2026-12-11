#include <assert.h>
#include <stdio.h>
#include "SDL3/SDL_rect.h"

int main(void) {
    SDL_Rect first = {0,0,10,8}, second = {6,3,10,10}, overlap;
    assert(SDL_GetRectIntersection(&first, &second, &overlap));
    assert(overlap.x == 6 && overlap.y == 3 && overlap.w == 4 && overlap.h == 5);
    second.x = 20;
    assert(!SDL_HasRectIntersection(&first, &second));
    assert(!SDL_GetRectIntersection(&first, &second, &overlap));
    puts("SDL rectangle intersection = (6,3), 4x5");
    return 0;
}
