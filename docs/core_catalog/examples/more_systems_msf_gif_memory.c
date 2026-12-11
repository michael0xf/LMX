#include <assert.h>
#include <stdio.h>
#include "msf_gif.h"
#include "stb_image.h"

int main(void) {
    unsigned char pixels[16] = {255,0,0,255, 255,0,0,255, 255,0,0,255, 255,0,0,255};
    MsfGifState state = {0};
    assert(msf_gif_begin(&state, 2, 2));
    assert(msf_gif_frame(&state, pixels, 10, 16, 8));
    MsfGifResult result = msf_gif_end(&state);
    assert(result.data && result.dataSize > 0);
    int width = 0, height = 0, channels = 0;
    unsigned char *rgb = stbi_load_from_memory(result.data, (int)result.dataSize, &width, &height, &channels, 3);
    assert(rgb && width == 2 && height == 2);
    for (int i = 0; i < 4; ++i) assert(rgb[3*i] >= 248 && rgb[3*i+1] <= 7 && rgb[3*i+2] <= 7);
    stbi_image_free(rgb);
    msf_gif_free(result);
    puts("GIF memory encode: 2x2 red, delay = 10 cs");
    return 0;
}
