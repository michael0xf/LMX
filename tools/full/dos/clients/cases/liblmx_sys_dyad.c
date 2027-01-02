#include "common.h"
#include "dyad/src/dyad.h"

int main(void)
{
    dyad_init();
    printf("%d ", dyad_getStreamCount());
    dyad_Stream *a = dyad_newStream(), *b = dyad_newStream();
    CHECK(a && b);
    printf("%d ", dyad_getStreamCount());
    dyad_shutdown();
    printf("%d", dyad_getStreamCount());
    return 0;
}
