#include <assert.h>
#include <stdio.h>
#include "quirc.h"
#include "qrcodegen.h"
#include <string.h>

int main(void) {
    struct quirc *reader = quirc_new();
    assert(reader);
    uint8_t temporary[qrcodegen_BUFFER_LEN_MAX], qr[qrcodegen_BUFFER_LEN_MAX];
    assert(qrcodegen_encodeText("LMX", temporary, qr, qrcodegen_Ecc_LOW, 1, 1, qrcodegen_Mask_0, false));
    int modules = qrcodegen_getSize(qr), side = (modules + 8) * 4;
    assert(quirc_resize(reader, side, side) == 0);
    int width, height;
    uint8_t *pixels = quirc_begin(reader, &width, &height);
    assert(pixels && width == side && height == side);
    memset(pixels, 255, (size_t)side * side);
    for (int y = 0; y < modules; ++y) for (int x = 0; x < modules; ++x) {
        if (!qrcodegen_getModule(qr, x, y)) continue;
        for (int dy = 0; dy < 4; ++dy) for (int dx = 0; dx < 4; ++dx)
            pixels[((y + 4) * 4 + dy) * side + (x + 4) * 4 + dx] = 0;
    }
    quirc_end(reader);
    assert(quirc_count(reader) == 1);
    struct quirc_code code;
    struct quirc_data data;
    quirc_extract(reader, 0, &code);
    assert(quirc_decode(&code, &data) == QUIRC_SUCCESS);
    assert(data.payload_len == 3 && memcmp(data.payload, "LMX", 3) == 0);
    quirc_destroy(reader);
    puts("QR decoded text = LMX");
    return 0;
}
