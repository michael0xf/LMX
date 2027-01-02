#include "common.h"
#include "qcbor/qcbor_spiffy_decode.h"

int main(void)
{
    unsigned char bytes[] = {0x18, 42};
    UsefulBufC data = {bytes, sizeof bytes};
    QCBORDecodeContext ctx;
    int64_t value;
    QCBORDecode_Init(&ctx, data, QCBOR_DECODE_MODE_NORMAL);
    QCBORDecode_GetInt64(&ctx, &value);
    CHECK(!QCBORDecode_Finish(&ctx));
    printf("%d", (int)value);
    return 0;
}
