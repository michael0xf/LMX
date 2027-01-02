#include "common.h"
#include "webp/mux.h"

#include "webp/encode.h"
#include "webp/decode.h"
static uint8_t *data;
static size_t encode(void)
{
    uint8_t in[] = {0, 230, 128, 255};
    return WebPEncodeLosslessRGBA(in, 1, 1, 4, &data);
}

int main(void)
{
    size_t n = encode();
    CHECK(n > 0 && data);
    WebPData d = {data, n};
    WebPMux *mux = WebPMuxCreate(&d, 1);
    CHECK(mux);
    int w, h;
    CHECK(WebPMuxGetCanvasSize(mux, &w, &h) == WEBP_MUX_OK);
    printf("%d %d", w, h);
    WebPMuxDelete(mux);
    WebPFree(data);
    return 0;
}
