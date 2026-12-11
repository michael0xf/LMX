#ifndef MORE_SYSTEMS_SPRITE_CALLBACKS_H
#define MORE_SYSTEMS_SPRITE_CALLBACKS_H
#include <assert.h>
#include <string.h>
#include "cute_spritebatch.h"
typedef struct { int submitted, created, freed; } more_systems_sprite_state;
static void more_systems_sprite_submit(spritebatch_sprite_t *sprites, int count, int w, int h, void *user) {
    more_systems_sprite_state *state = user;
    assert(w == 2 && h == 2);
    for (int i = 0; i < count; ++i) assert(sprites[i].texture_id == 1);
    state->submitted += count;
}
static void more_systems_sprite_pixels(SPRITEBATCH_U64 id, void *out, int size, void *user) {
    (void)user;
    assert(id == 7 && size == 16);
    memset(out, 255, (size_t)size);
}
static SPRITEBATCH_U64 more_systems_sprite_create(void *pixels, int w, int h, void *user) {
    more_systems_sprite_state *state = user;
    assert(pixels && w == 2 && h == 2);
    return (SPRITEBATCH_U64)++state->created;
}
static void more_systems_sprite_delete(SPRITEBATCH_U64 id, void *user) {
    more_systems_sprite_state *state = user;
    assert(id == 1);
    ++state->freed;
}
#endif
