#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "pcre2.h"

int main(void)
{
    int error;
    PCRE2_SIZE offset;
    pcre2_code_8 *pattern = pcre2_compile_8((PCRE2_SPTR8)"^([a-z]+)=([0-9]+)$", PCRE2_ZERO_TERMINATED, 0, &error, &offset, NULL);
    pcre2_match_data_8 *match;
    PCRE2_SIZE *bounds;
    assert(pattern != NULL);
    match = pcre2_match_data_create_from_pattern_8(pattern, NULL);
    assert(match != NULL);
    assert(pcre2_match_8(pattern, (PCRE2_SPTR8)"item=42", 7, 0, 0, match, NULL) == 3);
    bounds = pcre2_get_ovector_pointer_8(match);
    assert(bounds[2] == 0 && bounds[3] == 4 && bounds[4] == 5 && bounds[5] == 7);
    assert(pcre2_match_8(pattern, (PCRE2_SPTR8)"item=x", 6, 0, 0, match, NULL) == PCRE2_ERROR_NOMATCH);
    pcre2_match_data_free_8(match);
    pcre2_code_free_8(pattern);
    puts("capture groups: item, 42; invalid record rejected");
    return 0;
}
