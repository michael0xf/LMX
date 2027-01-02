#include "common.h"

/* The PE32 DLL exports both decorated entry points and aliases. The callee
   always pops the arguments, even when imported under an undecorated name. */
#if defined(_WIN32) && !defined(_WIN64)
#define APU_CALL __stdcall
#else
#define APU_CALL
#endif
extern int APU_CALL apr_base64_encode_binary(char *, const unsigned char *, int);
extern int APU_CALL apr_base64_decode_binary(unsigned char *, const char *);

int main(void)
{
    char text[16];
    unsigned char out[16];
    CHECK(apr_base64_encode_binary(text, (const unsigned char *)"LMX", 3) == 5);
    CHECK(apr_base64_decode_binary(out, text) == 3);
    printf("%s ", text);
    fwrite(out, 1, 3, stdout);
    return 0;
}
