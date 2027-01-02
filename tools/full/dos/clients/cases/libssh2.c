#include "common.h"
#include "noise.h"
#include "libssh2.h"

int main(void)
{
    CHECK(disk_activity());
    CHECK(!libssh2_init(0));
    LIBSSH2_SESSION *c = libssh2_session_init();
    CHECK(c);
    printf("%d ", libssh2_session_get_blocking(c));
    libssh2_session_set_blocking(c, 0);
    printf("%d", libssh2_session_get_blocking(c));
    CHECK(!libssh2_session_free(c));
    libssh2_exit();
    return 0;
}
