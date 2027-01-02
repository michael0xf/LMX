#include "lmx_sokol_backend.h"
#include "sokol_gl.h"
#include "sokol_framebuffer.h"
#include <SDL3/SDL.h>
#include <stdio.h>

#define CHECK(x) do { if (!(x)) { printf("FAIL %d %s (%s)\n", __LINE__, #x, SDL_GetError()); return 1; } } while (0)

static int pixel(int x, int y, unsigned r, unsigned g, unsigned b)
{
    SDL_Surface *s = lmx_sokol_dos_surface();
    Uint8 red, green, blue, alpha;
    if (!s || !SDL_ReadSurfacePixel(s, x, y, &red, &green, &blue, &alpha)) return 0;
    if (red == r && green == g && blue == b && alpha == 255) {
        printf("%02x%02x%02x%02x", red, green, blue, alpha);
        return 1;
    }
    printf("At %d,%d got %u %u %u %u\n", x, y, red, green, blue, alpha);
    return 0;
}

int main(void)
{
    CHECK(lmx_sokol_compiled_backend() == SG_BACKEND_DOS);
    sg_setup(&(sg_desc){.environment.defaults.depth_format = SG_PIXELFORMAT_NONE});
    CHECK(sg_isvalid() && sg_query_backend() == SG_BACKEND_DOS);
    sgl_setup(&(sgl_desc_t){.max_vertices = 48, .max_commands = 16});
    sgl_begin_triangles();
    sgl_v2f_c3f(-0.8f, -0.8f, 1, 0, 0);
    sgl_v2f_c3f(0.8f, -0.8f, 1, 0, 0);
    sgl_v2f_c3f(0, 0.8f, 1, 0, 0);
    sgl_end();
    sg_pass pass = {
        .swapchain = {.width = 64, .height = 48},
        .action.colors[0] = {.load_action = SG_LOADACTION_CLEAR, .clear_value = {0, 0, 1, 1}}
    };
    sg_begin_pass(&pass);
    sgl_draw();
    sg_end_pass();
    sg_commit();
    CHECK(pixel(1, 1, 0, 0, 255));
    CHECK(pixel(32, 24, 255, 0, 0));
    sgl_shutdown();

    sfb_setup(&(sfb_desc){0});
    sfb_framebuffer fb = sfb_make_framebuffer(&(sfb_framebuffer_desc){
        .width = 2, .height = 2, .format = SFB_FORMAT_PALETTE8});
    unsigned char indices[4] = {1, 2, 2, 1};
    unsigned colors[256] = {0, 0xff00ff00U, 0xff00ffffU};
    sfb_update(fb, &(sfb_update_desc){
        .pixels = {indices, sizeof indices}, .palette = {colors, sizeof colors}});
    sg_begin_pass(&pass);
    sfb_render(fb);
    sg_end_pass();
    sg_commit();
    CHECK(pixel(2, 2, 0, 255, 0));
    CHECK(pixel(61, 2, 255, 255, 0));
    sfb_destroy_framebuffer(fb);
    sfb_shutdown();
    sg_shutdown();
    return 0;
}
