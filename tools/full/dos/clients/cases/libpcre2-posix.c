#include "common.h"
#include "pcre2/src/pcre2posix.h"

int main(void)
{
    regex_t r;
    CHECK(!pcre2_regcomp(&r, "[0-9]+", 0));
    regmatch_t m;
    CHECK(!pcre2_regexec(&r, "abc42", 1, &m, 0));
    printf("%d %d", (int)m.rm_so, (int)m.rm_eo);
    pcre2_regfree(&r);
    return 0;
}
