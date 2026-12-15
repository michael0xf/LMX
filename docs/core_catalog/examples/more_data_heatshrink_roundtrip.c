#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "heatshrink_encoder.h"
#include "heatshrink_decoder.h"

int main(void)
{
    uint8_t input[] = "abababababababababababababababab";
    uint8_t compressed[64], restored[64];
    heatshrink_encoder *encoder = heatshrink_encoder_alloc(8, 4);
    heatshrink_decoder *decoder = heatshrink_decoder_alloc(64, 8, 4);
    size_t accepted, produced, encoded = 0, decoded = 0;
    int finished = 0;
    HSE_poll_res poll;
    HSE_finish_res finish;
    HSD_poll_res decode_poll;
    assert(encoder != NULL && decoder != NULL);
    assert(heatshrink_encoder_sink(encoder, input, 32, &accepted) == HSER_SINK_OK && accepted == 32);
    while (!finished) {
        finish = heatshrink_encoder_finish(encoder); assert(finish >= 0);
        poll = HSER_POLL_MORE;
        while (poll == HSER_POLL_MORE) {
            assert(encoded < sizeof compressed);
            poll = heatshrink_encoder_poll(encoder, compressed + encoded, sizeof compressed - encoded, &produced);
            assert(poll >= 0); encoded += produced;
        }
        finished = finish == HSER_FINISH_DONE;
    }
    assert(encoded < 32);
    assert(heatshrink_decoder_sink(decoder, compressed, encoded, &accepted) == HSDR_SINK_OK && accepted == encoded);
    decode_poll = HSDR_POLL_MORE;
    while (decode_poll == HSDR_POLL_MORE) {
        assert(decoded < sizeof restored);
        decode_poll = heatshrink_decoder_poll(decoder, restored + decoded, sizeof restored - decoded, &produced);
        assert(decode_poll >= 0); decoded += produced;
    }
    assert(heatshrink_decoder_finish(decoder) == HSDR_FINISH_DONE);
    assert(decoded == 32 && memcmp(input, restored, 32) == 0);
    heatshrink_decoder_free(decoder); heatshrink_encoder_free(encoder);
    puts("heatshrink: compressed and restored 32 bytes");
    return 0;
}
