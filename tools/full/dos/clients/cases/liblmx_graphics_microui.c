#include "common.h"
#include "microui/src/microui.h"

int main(void)
{
    mu_Rect r = mu_rect(1, 2, 30, 40);
    printf("%d %d %d %d", r.x, r.y, r.w, r.h);
    return 0;
}
