#include "common.h"
#include "make_jpg.h"
extern void njInit(void), njDone(void);
extern int njDecode(const void *, int), njGetWidth(void), njGetHeight(void);

int main(void)
{
    CHECK(encode());
    njInit();
    CHECK(njDecode(jpg, size) == 0);
    printf("%d %d", njGetWidth(), njGetHeight());
    njDone();
    return 0;
}
