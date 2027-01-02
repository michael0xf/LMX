#include "common.h"
typedef struct mpd_t mpd_t;
extern mpd_t *mpd_qnew(void);
extern void mpd_qset_string_exact(mpd_t *, const char *, uint32_t *);
extern int32_t mpd_qget_i32(const mpd_t *, uint32_t *);
extern void mpd_del(mpd_t *);

int main(void)
{
    uint32_t status = 0;
    mpd_t *n = mpd_qnew();
    CHECK(n);
    mpd_qset_string_exact(n, "4.2e1", &status);
    CHECK(!status);
    printf("%d", (int)mpd_qget_i32(n, &status));
    mpd_del(n);
    CHECK(!status);
    return 0;
}
