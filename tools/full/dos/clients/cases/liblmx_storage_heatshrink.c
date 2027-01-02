#include "common.h"
#include "heatshrink/heatshrink_encoder.h"
#include "heatshrink/heatshrink_decoder.h"

int main(void)
{
    heatshrink_encoder *e = heatshrink_encoder_alloc(8, 4);
    CHECK(e);
    uint8_t in[128], buf[1024], out[1024];
    memset(in, 42, sizeof in);
    size_t n, m;
    CHECK(!heatshrink_encoder_sink(e, in, sizeof in, &n) && n == 128);
    CHECK(heatshrink_encoder_finish(e) == 1);
    CHECK(!heatshrink_encoder_poll(e, buf, sizeof buf, &n) && n > 0 && n < 128);
    heatshrink_encoder_free(e);
    heatshrink_decoder *d = heatshrink_decoder_alloc(1024, 8, 4);
    CHECK(d);
    CHECK(!heatshrink_decoder_sink(d, buf, n, &m) && m == n);
    CHECK(!heatshrink_decoder_poll(d, out, sizeof out, &m) && m == 128 && !memcmp(in, out, m));
    printf("%d %02x %02x", (int)m, out[0], out[127]);
    heatshrink_decoder_free(d);
    return 0;
}
