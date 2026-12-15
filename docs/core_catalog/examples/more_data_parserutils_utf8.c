#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <parserutils/charset/utf8.h>

int main(void)
{
    const uint8_t input[] = {0xce, 0xbb};
    uint8_t output[4];
    uint32_t codepoint = 0;
    size_t length = 0;
    assert(parserutils_charset_utf8_to_ucs4(input, 2, &codepoint, &length) == PARSERUTILS_OK);
    assert(codepoint == 0x03bb && length == 2);
    uint8_t *cursor = output;
    length = sizeof output;
    assert(parserutils_charset_utf8_from_ucs4(codepoint, &cursor, &length) == PARSERUTILS_OK);
    assert(cursor == output + 2);
    assert(length == 2 && memcmp(input, output, 2) == 0);
    assert(parserutils_charset_utf8_to_ucs4(input, 1, &codepoint, &length) == PARSERUTILS_NEEDDATA);
    puts("UTF-8 lambda: U+03BB, 2 bytes; truncation detected");
    return 0;
}
