#include "common.h"
#include "libhubbub/src/charset/detect.h"

int main(void)
{
    char s[] = "text/html; charset=UTF-8";
    printf("%d", hubbub_charset_parse_content((uint8_t *)s, sizeof s - 1));
    return 0;
}
