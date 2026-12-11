#include <assert.h>
#include <stdio.h>
#include "more_systems_sprite_callbacks.h"

int main(void) {
    spritebatch_config_t config;
    spritebatch_t batch;
    spritebatch_sprite_t sprite = {0};
    more_systems_sprite_state state = {0};
    spritebatch_set_default_config(&config);
    config.batch_callback = more_systems_sprite_submit;
    config.get_pixels_callback = more_systems_sprite_pixels;
    config.generate_texture_callback = more_systems_sprite_create;
    config.delete_texture_callback = more_systems_sprite_delete;
    assert(spritebatch_init(&batch, &config, &state) == 0);
    sprite.image_id = 7;
    sprite.w = sprite.h = 2;
    for (int i = 0; i < 3; ++i) spritebatch_push(&batch, sprite);
    spritebatch_flush(&batch);
    assert(state.submitted == 3 && state.created == 1);
    spritebatch_term(&batch);
    assert(state.freed == 1);
    puts("sprites submitted = 3; textures created/freed = 1/1");
    return 0;
}
