#include "common.h"
#include "lmx_sokol_backend.h"
#include "sokol_time.h"

int main(void)
{
    /* No graphics device is required to check the selected renderer or the timer. */
    sg_backend b = lmx_sokol_compiled_backend();
    CHECK(b >= SG_BACKEND_GLCORE && b < SG_BACKEND_DUMMY);
    stm_setup();
    uint64_t t = stm_diff(45000000, 3000000);
    CHECK(t == 42000000);
    printf("%.0f %.0f", stm_ms(t), stm_us(t));
    return 0;
}
