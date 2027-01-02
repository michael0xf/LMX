#include "common.h"
extern int apr_base64_encode_binary(char *, const unsigned char *, int);
extern int apr_base64_decode_binary(unsigned char *, const char *);

int main(void)
{
    char text[16];
    unsigned char out[16];
    CHECK(apr_base64_encode_binary(text, (const unsigned char *)"LMX", 3) > 0);
    CHECK(apr_base64_decode_binary(out, text) == 3);
    printf("%s ", text);
    fwrite(out, 1, 3, stdout);
    return 0;
}
