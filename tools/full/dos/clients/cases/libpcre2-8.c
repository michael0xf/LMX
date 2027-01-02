#include "common.h"
#include "pcre2/src/pcre2.h.generic"

int main(void)
{
    int err;
    PCRE2_SIZE off;
    pcre2_code *code = pcre2_compile((PCRE2_SPTR) "[0-9]+", 6, 0, &err, &off, 0);
    CHECK(code);
    pcre2_match_data *md = pcre2_match_data_create(2, 0);
    CHECK(md);
    int rc = pcre2_match(code, (PCRE2_SPTR) "abc42", 5, 0, 0, md, 0);
    CHECK(rc > 0);
    PCRE2_SIZE *x = pcre2_get_ovector_pointer(md);
    printf("%d %d %d", rc, (int)x[0], (int)x[1]);
    pcre2_match_data_free(md);
    pcre2_code_free(code);
    return 0;
}
