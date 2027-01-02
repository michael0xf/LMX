#include "common.h"
#include "mpdecimal.h"

int main(void)
{
    mpd_context_t ctx;
    mpd_defaultcontext(&ctx);
    mpd_t *n = mpd_qnew();
    CHECK(n);
    mpd_set_i32(n, 42, &ctx);
    char *s = mpd_to_sci(n, 0);
    CHECK(s);
    printf("%s", s);
    mpd_free(s);
    mpd_del(n);
    return 0;
}
