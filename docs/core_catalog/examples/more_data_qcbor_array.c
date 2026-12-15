#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include "qcbor/qcbor_encode.h"
#include "qcbor/qcbor_spiffy_decode.h"

int main(void)
{
    uint8_t bytes[32];
    UsefulBuf storage = {bytes, sizeof bytes};
    UsefulBufC encoded;
    QCBOREncodeContext encoder;
    QCBORDecodeContext decoder;
    int64_t first = 0, second = 0;
    QCBOREncode_Init(&encoder, storage);
    QCBOREncode_OpenArray(&encoder);
    QCBOREncode_AddInt64(&encoder, 7); QCBOREncode_AddInt64(&encoder, -2);
    QCBOREncode_CloseArray(&encoder);
    assert(QCBOREncode_Finish(&encoder, &encoded) == QCBOR_SUCCESS);
    assert(encoded.len == 3 && bytes[0] == 0x82 && bytes[1] == 7 && bytes[2] == 0x21);
    QCBORDecode_Init(&decoder, encoded, QCBOR_DECODE_MODE_NORMAL);
    QCBORDecode_EnterArray(&decoder, NULL);
    QCBORDecode_GetInt64(&decoder, &first); QCBORDecode_GetInt64(&decoder, &second);
    QCBORDecode_ExitArray(&decoder);
    assert(QCBORDecode_Finish(&decoder) == QCBOR_SUCCESS && first == 7 && second == -2);
    puts("QCBOR array: 7, -2; 3 bytes");
    return 0;
}
